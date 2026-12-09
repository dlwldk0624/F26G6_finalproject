import logging
from datetime import datetime, timezone
from uuid import uuid4

import pandas as pd
import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
CHALLENGE_PAGE = "pages/3_Final_Challenge.py"
HOME_PAGE = "app.py"
logger = logging.getLogger(__name__)




REVIEW_ITEMS = [
    (
        'g1',
        'Choose the best question word.\n\nA: ______ is the school concert?  \nB: It’s on June 18th.',
        ['Why', 'When', 'Where', 'What'],
        'When',
        'When asks about a time or date.',
    ),
    (
        'g2',
        'Complete the dialogue.\n\nA: Why do you like birthday parties?  \nB: ______ I can spend time with my friends.',
        ['When', 'Where', 'Because', 'What'],
        'Because',
        'Because introduces a reason.',
    ),
    (
        'g3',
        'Which sentence is grammatically correct?',
        ['The party is on October 21th.', 'The party is in October 21st.', 'The party is at October 21nd.', 'The party is on October 21st.'],
        'The party is on October 21st.',
        'Use on for an event on a specific date. The ordinal form of 21 is 21st.',
    ),
    (
        'g4',
        'What is the correct ordinal form of 12?',
        ['12nd', '12th', '12rd', '12st'],
        '12th',
        'The ordinal form of 12 is twelfth (12th).',
    ),
    (
        'g5',
        'Choose the correct preposition.\n\nOur class party is ______ September 8th.',
        ['in', 'at', 'from', 'on'],
        'on',
        'Use on when saying that an event happens on a specific date.',
    ),
    (
        'r1',
        'Which sentence best summarizes the story?',
        ['Hajun learns how to prepare food for a camp dinner.', 'Hajun enjoys a birthday celebration with traditions from five countries.', 'Hajun and his friends travel to five countries.'],
        'Hajun enjoys a birthday celebration with traditions from five countries.',
        'The whole story describes birthday traditions shared by Hajun’s friends.',
    ),
    (
        'r2',
        'Who brings the long noodles at lunch?',
        ['Lena', 'Diego', 'Mei'],
        'Mei',
        'Paragraph 4: At lunch, Mei brings a big bowl of long noodles.',
    ),
    (
        'r3',
        'What does Lucas do in the evening?',
        ['He pulls Hajun’s ear.', 'He hangs a piñata.', 'He brings seaweed soup.'],
        'He pulls Hajun’s ear.',
        'Paragraph 5: Lucas gently pulls Hajun’s ear.',
    ),
    (
        'r4',
        'Why does seaweed soup remind Hajun of his mom?',
        ['Because his mom makes long noodles.', 'Because his mom works at the camp.', 'Because mothers eat it after they have a baby.'],
        'Because mothers eat it after they have a baby.',
        'Paragraph 3 explains the connection between seaweed soup and mothers.',
    ),
    (
        'r5',
        'Why does Lena finally say ‘Happy birthday’ to Hajun?',
        ['Because it is now his birthday.', 'Because she thinks early greetings bring good luck.', 'Because Hajun is leaving the camp.'],
        'Because it is now his birthday.',
        'Paragraph 2 explains why Lena wants to wait. In paragraph 6, it is already Hajun’s birthday.',
    ),
]

def get_user_id():
    user = st.session_state.get("user")
    uid = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    return str(uid) if uid else None



def get_score_client(user_id):
    client = st.session_state.get("supabase_client")
    if client is None or not user_id:
        raise RuntimeError("No signed-in session")
    session = client.auth.get_session()
    if not session or not session.user or str(session.user.id) != str(user_id):
        raise RuntimeError("Invalid signed-in session")
    return client


def save_challenge_result(result):
    try:
        user_id = get_user_id()
        if not user_id or result.get("user_id") != user_id:
            raise RuntimeError("Wrong account")
        client = get_score_client(user_id)
        fields = "attempt_id,user_id,lesson_id,grammar_score,reading_score,total_score,total_questions,answers,submitted_at,attempt".split(",")
        payload = {key: result[key] for key in fields}
        client.table("challenge_results").upsert(
            payload, on_conflict="attempt_id", ignore_duplicates=True
        ).execute()
        rows = (client.table("challenge_results")
                .select(",".join(fields))
                .eq("user_id", user_id).eq("lesson_id", LESSON_ID)
                .eq("attempt_id", result["attempt_id"]).limit(1).execute().data)
        if not rows or any(rows[0].get(k) != payload[k] for k in fields if k != "submitted_at"):
            raise RuntimeError("Saved score could not be confirmed")
        return True
    except Exception as exc:
        logger.warning("Challenge save failed (%s)", type(exc).__name__)
        return False

def load_score_history(user_id, table, fields, date_field):
    client = get_score_client(user_id)
    records = []
    offset = 0
    while True:
        query = (client.table(table).select(fields)
                 .eq("user_id", user_id).eq("lesson_id", LESSON_ID))
        if table == "reading_scores":
            query = query.eq("activity_id", "reading-check")
        rows = (query.order(date_field).order("attempt_id")
                .range(offset, offset + 99).execute().data or [])
        if not rows:
            break
        records.extend(rows)
        offset += len(rows)
    return records


def merge_history(local, remote, date_field):
    combined = {}
    for row in local + remote:
        key = row.get("attempt_id")
        if key:
            combined[str(key)] = row
    def sort_key(row):
        try:
            dt = datetime.fromisoformat(str(row[date_field]).replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return (dt.timestamp(), str(row.get("attempt_id", "")))
        except (ValueError, TypeError, KeyError, OverflowError):
            return (0, str(row.get("attempt_id", "")))
    return sorted(combined.values(), key=sort_key)


def get_history(user_id):
    local = [r for r in st.session_state.get("challenge_results_history", [])
             if isinstance(r, dict) and r.get("user_id") == user_id
             and r.get("lesson_id") == LESSON_ID]
    if not user_id:
        return local, [], True
    try:
        remote = load_score_history(user_id, "challenge_results", "attempt_id,user_id,lesson_id,grammar_score,reading_score,total_score,total_questions,answers,submitted_at,attempt", "submitted_at")
        return merge_history(local, remote, "submitted_at"), remote, True
    except Exception as exc:
        logger.warning("Challenge history load failed (%s)", type(exc).__name__)
        return local, [], False


def format_date(value):
    if not value:
        return "—"
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is not None:
            return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        return dt.strftime("%Y-%m-%d %H:%M")
    except (TypeError, ValueError):
        return str(value)


def review_matches(result):


    answers = result.get("answers")
    if not isinstance(answers, dict):
        return False
    if set(answers) != {q[0] for q in REVIEW_ITEMS}:
        return False
    if any(answers[qid] not in options for qid, _, options, _, _ in REVIEW_ITEMS):
        return False
    grammar = sum(answers[qid] == correct for qid, _, _, correct, _ in REVIEW_ITEMS if qid.startswith("g"))
    reading = sum(answers[qid] == correct for qid, _, _, correct, _ in REVIEW_ITEMS if qid.startswith("r"))
    return (
        result.get("grammar_score") == grammar
        and result.get("reading_score") == reading
        and result.get("total_score") == grammar + reading
        and result.get("total_questions") == len(REVIEW_ITEMS)
    )


def get_reading_history(user_id):
    owner = user_id or "guest"
    records = st.session_state.get("reading_check_results", {})
    local = [r for r in records.get(owner, [])
             if isinstance(r, dict) and r.get("user_id") == user_id
             and r.get("lesson_id") == LESSON_ID] if isinstance(records, dict) else []
    if not user_id:
        return local, [], True
    try:
        remote = load_score_history(user_id, "reading_scores",
            "attempt_id,user_id,lesson_id,activity_id,score,total,percentage,answers,completed_at",
            "completed_at")
        return merge_history(local, remote, "completed_at"), remote, True
    except Exception as exc:
        logger.warning("Reading history load failed (%s)", type(exc).__name__)
        return local, [], False


def start_new_attempt(user_id, history):
    s = st.session_state
    owner = f"user:{user_id}" if user_id else "guest"
    attempts = [r.get("attempt") for r in history]
    if s.get("final_challenge_owner") == owner:
        attempts.append(s.get("final_challenge_attempt"))
    last_attempt = max((a for a in attempts if type(a) is int and a > 0), default=0)
    s.final_challenge_answers = {}
    s.final_challenge_index = 0
    s.final_challenge_submitted = False
    s.final_challenge_result = None
    s.final_challenge_saved = False
    s.final_challenge_attempt = last_attempt + 1
    s.final_challenge_epoch = uuid4().hex
    s.final_challenge_owner = owner


def navigate(path):
    try:
        st.switch_page(path)
    except StreamlitAPIException:
        st.warning("Page unavailable. Check the filename or use the app navigation.")


def get_notes_client(user_id):
    client = st.session_state.get("supabase_client")
    if client is None or not user_id:
        raise RuntimeError("No signed-in session")
    session = client.auth.get_session()
    if not session or not session.user or str(session.user.id) != user_id:
        raise RuntimeError("Invalid signed-in session")
    return client


def load_my_grammar_notes(user_id):
    if not user_id:
        rules = st.session_state.get("local_rule_summary", "") or ""
        examples = st.session_state.get("local_custom_examples", "") or ""
        return {"rule_summary": rules, "custom_examples": examples} if rules or examples else None
    client = get_notes_client(user_id)
    rows = (
        client.table("grammar_notes")
        .select("rule_summary,custom_examples")
        .eq("user_id", user_id)
        .eq("lesson_id", LESSON_ID)
        .limit(1)
        .execute()
        .data
    )
    return rows[0] if rows else None


def update_my_grammar_notes(user_id, rules, examples):
    if not rules.strip() and not examples.strip():
        raise ValueError("At least one note is required")
    if user_id != get_user_id():
        raise RuntimeError("Account changed")
    if user_id:
        client = get_notes_client(user_id)
        client.table("grammar_notes").upsert(
            {
                "user_id": user_id,
                "lesson_id": LESSON_ID,
                "rule_summary": rules,
                "custom_examples": examples,
            },
            on_conflict="user_id,lesson_id",
        ).execute()
        saved = load_my_grammar_notes(user_id)
        if not saved or saved.get("rule_summary") != rules or saved.get("custom_examples") != examples:
            raise RuntimeError("Could not confirm saved notes")
    else:
        st.session_state["local_rule_summary"] = rules
        st.session_state["local_custom_examples"] = examples
    for key in ("grammar_rule_input", "grammar_example_input", "grammar_notes_cache"):
        st.session_state.pop(key, None)


def grammar_notes_text(rules, examples):
    return (
        "Birthday English Trip - Lesson 5\n"
        "My Grammar Notes\n\n"
        "My Grammar Rules\n"
        f"{rules}\n\n"
        "My Example Sentences\n"
        f"{examples}\n"
    )


def render_my_grammar_notes(user_id):
    st.divider()
    st.header("📝 My Grammar Notes")
    st.caption("Lesson 5 · Learning Focus 1")
    st.caption("Your saved notes from Supabase." if user_id else "Guest mode: notes are available only in this session.")
    owner = user_id or "guest"
    edit_key = f"my_results_notes_edit_{owner}"
    notice_key = f"my_results_notes_notice_{owner}"
    if st.session_state.pop(notice_key, False):
        st.success("Your grammar notes were updated!")
    try:
        note = load_my_grammar_notes(user_id)
    except Exception as exc:
        logger.warning("Grammar notes lookup failed (%s)", type(exc).__name__)
        st.warning("Your notes could not be loaded. Check your sign-in or database connection and try again.")
        if st.button("↻ Reload Notes", key=f"my_results_notes_reload_{owner}"):
            st.rerun()
        return

    if note is None:
        st.info("No saved grammar notes yet. Open Grammar → My Rules & Examples to write your notes.")
        if st.button("🧩 Go to Grammar", key=f"my_results_notes_grammar_{owner}"):
            navigate("pages/1_Grammar.py")
        return

    rules = note.get("rule_summary") or ""
    examples = note.get("custom_examples") or ""
    with st.container(border=True):
        st.subheader("📚 My Grammar Rules")
        if rules:
            st.text(rules)
        else:
            st.caption("No rules written yet.")
    with st.container(border=True):
        st.subheader("✍️ My Example Sentences")
        if examples:
            st.text(examples)
        else:
            st.caption("No examples written yet.")

    left, right = st.columns(2)
    with left:
        if st.button("✏️ Edit My Notes", key=f"my_results_notes_open_{owner}", use_container_width=True):
            st.session_state[edit_key] = uuid4().hex
            st.rerun()
    with right:
        st.download_button(
            "⬇️ Download Notes",
            data=grammar_notes_text(rules, examples).encode("utf-8"),
            file_name="Lesson_5_My_Grammar_Notes.txt",
            mime="text/plain",
            key=f"my_results_notes_download_{owner}",
            use_container_width=True,
            on_click="ignore",
        )

    revision = st.session_state.get(edit_key)
    if revision:
        with st.form(f"my_results_notes_form_{owner}_{revision}"):
            new_rules = st.text_area("My Grammar Rules", value=rules, height=150, key=f"my_results_notes_rules_{owner}_{revision}")
            new_examples = st.text_area("My Example Sentences", value=examples, height=180, key=f"my_results_notes_examples_{owner}_{revision}")
            save_col, cancel_col = st.columns(2)
            with save_col:
                save = st.form_submit_button("💾 Save Changes", type="primary", use_container_width=True)
            with cancel_col:
                cancel = st.form_submit_button("Cancel", use_container_width=True)
            if cancel:
                st.session_state.pop(edit_key, None)
                st.rerun()
            if save:
                if not new_rules.strip() and not new_examples.strip():
                    st.warning("Please write at least one grammar rule or example before saving.")
                else:
                    try:
                        update_my_grammar_notes(user_id, new_rules, new_examples)
                    except Exception as exc:
                        logger.warning("Grammar notes update failed (%s)", type(exc).__name__)
                        st.error("Could not confirm your saved changes. Your draft is still here. Please try again.")
                    else:
                        st.session_state.pop(edit_key, None)
                        st.session_state[notice_key] = True
                        st.rerun()


def render_my_results():
    user_id = get_user_id()
    user_history, saved_history, challenge_loaded = get_history(user_id)
    reading_history, saved_reading, reading_loaded = get_reading_history(user_id)
    owner = user_id or "guest"

    st.caption("✈️ Birthday English Trip · Lesson 5")
    st.title("📊 My Results")
    st.caption("Signed-in user" if user_id else "Guest mode · current session")

    st.header("🏆 Final Challenge")
    if user_id:
        if not challenge_loaded:
            st.warning("Could not load saved Final Challenge scores. Showing available session results only.")
        else:
            saved_ids = {str(r.get("attempt_id")) for r in saved_history}
            pending = [r for r in user_history if str(r.get("attempt_id")) not in saved_ids]
            if pending:
                st.warning(f"{len(pending)} result(s) have not been saved permanently. Retry before signing out.")
                if st.button("↻ Save pending challenge results", key="my_results_retry_save"):
                    for record in pending:
                        ok = save_challenge_result(record)
                        current = st.session_state.get("final_challenge_result") or {}
                        if ok and current.get("attempt_id") == record.get("attempt_id"):
                            st.session_state["final_challenge_saved"] = True
                    st.rerun()

    if not user_history:
        st.info("No completed Final Challenge yet. Complete the challenge to see your results.")
    else:

        recent = list(reversed(user_history))
        labels = [
            f"Attempt {r.get('attempt', '—')} · {format_date(r.get('submitted_at'))} · "
            f"{r.get('total_score', 0)}/{r.get('total_questions', 10)}"
            for r in recent
        ]
        selected = st.selectbox(
            "Select an attempt", range(len(recent)),
            format_func=lambda i: labels[i],
            key=f"my_results_attempt_{owner}_{len(recent)}"
        )
        result = recent[selected]
        total = result.get("total_questions", 10)
        grammar_total = sum(q[0].startswith("g") for q in REVIEW_ITEMS)
        reading_total = len(REVIEW_ITEMS) - grammar_total
        grammar = result.get("grammar_score", 0)
        reading = result.get("reading_score", 0)
        score = result.get("total_score", 0)

        c1, c2, c3 = st.columns(3)
        c1.metric("Grammar", f"{grammar} / {grammar_total}")
        c2.metric("Reading", f"{reading} / {reading_total}")
        c3.metric("Total", f"{score} / {total}")
        if isinstance(score, (int, float)) and isinstance(total, (int, float)) and total > 0:
            ratio = max(0.0, min(1.0, score / total))
            st.progress(ratio, text=f"Final score: {ratio:.0%}")
        st.caption(f"Submitted: {format_date(result.get('submitted_at'))}")

        with st.expander("Review answers and explanations", expanded=False):
            if not review_matches(result):
                st.warning("This attempt cannot be matched to the current question bank. Its saved scores are shown, but answer review is unavailable.")
            else:
                answers = result["answers"]
                for qid, question, _, correct, explanation in REVIEW_ITEMS:
                    label = ("Grammar " if qid.startswith("g") else "Reading ") + qid[1:]
                    chosen = answers[qid]
                    is_correct = chosen == correct
                    st.markdown(f"**{label}** · {'✅ Correct' if is_correct else '❌ Incorrect'}")
                    st.markdown(question)
                    st.write("Your answer:", chosen)
                    if not is_correct:
                        st.write("Correct answer:", correct)
                    st.caption(explanation)
                    st.divider()

        st.subheader("Challenge History")
        rows = [{
            "Attempt": r.get("attempt", "—"),
            "Date": format_date(r.get("submitted_at")),
            "Grammar": f"{r.get('grammar_score', 0)} / {grammar_total}",
            "Reading": f"{r.get('reading_score', 0)} / {reading_total}",
            "Total": f"{r.get('total_score', 0)} / {r.get('total_questions', 10)}",
        } for r in recent]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.divider()
    st.header("📖 Reading Check History")
    if not reading_loaded:
        st.warning("Could not load saved Reading scores. Showing available session results only.")
    elif user_id:
        saved_reading_ids = {str(r.get("attempt_id")) for r in saved_reading}
        if any(str(r.get("attempt_id")) not in saved_reading_ids for r in reading_history):
            st.warning("Some Reading Check results are available in this session only; permanent saving has not been confirmed.")
    st.caption("Practice scores from Reading Time, separate from Final Challenge scores.")
    if not reading_history:
        st.info("No completed Reading Check yet.")
    else:
        rows = [{
            "Date": format_date(r.get("completed_at")),
            "Score": f"{r.get('score', 0)} / {r.get('total', 5)}",
            "Percentage": f"{r.get('percentage', 0)}%",
        } for r in reversed(reading_history)]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    render_my_grammar_notes(user_id)

    if user_id:
        st.caption("Storage note: Saved Final Challenge scores, Reading Check scores and grammar notes are loaded from Supabase. Grammar Mini Quiz is practice only. Unsaved session results may be lost when you sign out.")
    else:
        st.caption("Guest mode: learning records are stored in this session only.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Try Again" if user_history else "▶ Start Challenge",
                     type="primary", use_container_width=True, key="my_results_retry"):
            start_new_attempt(user_id, user_history)
            navigate(CHALLENGE_PAGE)
    with col2:
        if st.button("🏠 Back to Home", use_container_width=True, key="my_results_home"):
            navigate(st.session_state.get("instructions_page", HOME_PAGE))


if __name__ == "__main__":
    render_my_results()
