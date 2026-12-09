import logging
from datetime import datetime, timezone
from uuid import uuid4

import pandas as pd
import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
CHALLENGE_PAGE = "pages/3_Final_Challenge.py"
HOME_PAGE = "app.py"

FINAL_RESULTS_TABLE = "final_challenge_results"
READING_SCORES_TABLE = "reading_scores"
GRAMMAR_SCORES_TABLE = "grammar_scores"

logger = logging.getLogger(__name__)

REVIEW_ITEMS = [
    (
        "g1",
        "Choose the best question word.\n\nA: ______ is the school concert?  \nB: It’s on June 18th.",
        ["Why", "When", "Where", "What"],
        "When",
        "When asks about a time or date.",
    ),
    (
        "g2",
        "Complete the dialogue.\n\nA: Why do you like birthday parties?  \nB: ______ I can spend time with my friends.",
        ["When", "Where", "Because", "What"],
        "Because",
        "Because introduces a reason.",
    ),
    (
        "g3",
        "Which sentence is grammatically correct?",
        [
            "The party is on October 21th.",
            "The party is in October 21st.",
            "The party is at October 21nd.",
            "The party is on October 21st.",
        ],
        "The party is on October 21st.",
        "Use on for an event on a specific date. The ordinal form of 21 is 21st.",
    ),
    (
        "g4",
        "What is the correct ordinal form of 12?",
        ["12nd", "12th", "12rd", "12st"],
        "12th",
        "The ordinal form of 12 is twelfth (12th).",
    ),
    (
        "g5",
        "Choose the correct preposition.\n\nOur class party is ______ September 8th.",
        ["in", "at", "from", "on"],
        "on",
        "Use on when saying that an event happens on a specific date.",
    ),
    (
        "r1",
        "Which sentence best summarizes the story?",
        [
            "Hajun learns how to prepare food for a camp dinner.",
            "Hajun enjoys a birthday celebration with traditions from five countries.",
            "Hajun and his friends travel to five countries.",
        ],
        "Hajun enjoys a birthday celebration with traditions from five countries.",
        "The whole story describes birthday traditions shared by Hajun’s friends.",
    ),
    (
        "r2",
        "Who brings the long noodles at lunch?",
        ["Lena", "Diego", "Mei"],
        "Mei",
        "Paragraph 4: At lunch, Mei brings a big bowl of long noodles.",
    ),
    (
        "r3",
        "What does Lucas do in the evening?",
        [
            "He pulls Hajun’s ear.",
            "He hangs a piñata.",
            "He brings seaweed soup.",
        ],
        "He pulls Hajun’s ear.",
        "Paragraph 5: Lucas gently pulls Hajun’s ear.",
    ),
    (
        "r4",
        "Why does seaweed soup remind Hajun of his mom?",
        [
            "Because his mom makes long noodles.",
            "Because his mom works at the camp.",
            "Because mothers eat it after they have a baby.",
        ],
        "Because mothers eat it after they have a baby.",
        "Paragraph 3 explains the connection between seaweed soup and mothers.",
    ),
    (
        "r5",
        "Why does Lena finally say ‘Happy birthday’ to Hajun?",
        [
            "Because it is now his birthday.",
            "Because she thinks early greetings bring good luck.",
            "Because Hajun is leaving the camp.",
        ],
        "Because it is now his birthday.",
        "Paragraph 2 explains why Lena wants to wait. In paragraph 6, it is already Hajun’s birthday.",
    ),
]


def get_user_id():
    user = st.session_state.get("user")
    uid = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    return str(uid) if uid else None


def get_supabase_client(user_id):
    client = st.session_state.get("supabase_client")

    if not client or not user_id:
        raise RuntimeError("Sign in from Home before loading saved results.")

    session = client.auth.get_session()

    if not session or not session.user or str(session.user.id) != str(user_id):
        raise RuntimeError("Your sign-in session has expired. Sign in again from Home.")

    return client


def log_failure(action, exc):
    logger.warning("%s failed (%s)", action, type(exc).__name__)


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


def parse_datetime(value):
    if not value:
        return datetime.min.replace(tzinfo=timezone.utc)

    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))

        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)

        return dt.astimezone(timezone.utc)

    except (TypeError, ValueError):
        return datetime.min.replace(tzinfo=timezone.utc)


def review_matches(result):
    answers = result.get("answers")

    if not isinstance(answers, dict):
        return False

    if set(answers) != {q[0] for q in REVIEW_ITEMS}:
        return False

    if any(
        answers[qid] not in options
        for qid, _, options, _, _ in REVIEW_ITEMS
    ):
        return False

    grammar = sum(
        answers[qid] == correct
        for qid, _, _, correct, _ in REVIEW_ITEMS
        if qid.startswith("g")
    )

    reading = sum(
        answers[qid] == correct
        for qid, _, _, correct, _ in REVIEW_ITEMS
        if qid.startswith("r")
    )

    return (
        result.get("grammar_score") == grammar
        and result.get("reading_score") == reading
        and result.get("total_score") == grammar + reading
        and result.get("total_questions") == len(REVIEW_ITEMS)
    )


def get_session_challenge_history(user_id):
    records = st.session_state.get("challenge_results_history", [])

    return [
        record
        for record in records
        if isinstance(record, dict)
        and record.get("user_id") == user_id
        and record.get("lesson_id") == LESSON_ID
    ]


def get_session_reading_history(user_id):
    owner = user_id or "guest"
    records = st.session_state.get("reading_check_results", {})

    if not isinstance(records, dict):
        return []

    return [
        record
        for record in records.get(owner, [])
        if isinstance(record, dict)
        and record.get("user_id") == user_id
        and record.get("lesson_id") == LESSON_ID
    ]


def merge_by_attempt_id(database_rows, session_rows, date_field):
    merged = {}

    for record in list(database_rows) + list(session_rows):
        if not isinstance(record, dict):
            continue

        attempt_id = record.get("attempt_id")

        if attempt_id:
            key = str(attempt_id)
        else:
            key = (
                f"{record.get('attempt', '')}|"
                f"{record.get(date_field, '')}|"
                f"{record.get('score', record.get('total_score', ''))}"
            )

        merged[key] = record

    return sorted(
        merged.values(),
        key=lambda record: parse_datetime(record.get(date_field)),
    )


def load_final_challenge_history(user_id):
    session_rows = get_session_challenge_history(user_id)

    if not user_id:
        return session_rows, None

    try:
        client = get_supabase_client(user_id)

        database_rows = (
            client.table(FINAL_RESULTS_TABLE)
            .select(
                "attempt_id,user_id,lesson_id,grammar_score,reading_score,"
                "total_score,total_questions,answers,attempt,submitted_at"
            )
            .eq("user_id", user_id)
            .eq("lesson_id", LESSON_ID)
            .order("submitted_at", desc=False)
            .limit(100)
            .execute()
            .data
        ) or []

        return (
            merge_by_attempt_id(
                database_rows,
                session_rows,
                "submitted_at",
            ),
            None,
        )

    except Exception as exc:
        log_failure("Final Challenge history load", exc)
        return (
            session_rows,
            "Final Challenge records could not be loaded from Supabase. "
            "Session results are shown when available.",
        )


def load_reading_history(user_id):
    session_rows = get_session_reading_history(user_id)

    if not user_id:
        return session_rows, None

    try:
        client = get_supabase_client(user_id)

        database_rows = (
            client.table(READING_SCORES_TABLE)
            .select(
                "attempt_id,user_id,lesson_id,activity_id,score,total,"
                "percentage,answers,completed_at"
            )
            .eq("user_id", user_id)
            .eq("lesson_id", LESSON_ID)
            .eq("activity_id", "reading-check")
            .order("completed_at", desc=False)
            .limit(100)
            .execute()
            .data
        ) or []

        return (
            merge_by_attempt_id(
                database_rows,
                session_rows,
                "completed_at",
            ),
            None,
        )

    except Exception as exc:
        log_failure("Reading history load", exc)
        return (
            session_rows,
            "Reading Check records could not be loaded from Supabase. "
            "Session results are shown when available.",
        )


def load_grammar_history(user_id):
    if not user_id:
        return [], None

    try:
        client = get_supabase_client(user_id)

        rows = (
            client.table(GRAMMAR_SCORES_TABLE)
            .select("attempt_id,user_id,lesson_id,score,total,created_at")
            .eq("user_id", user_id)
            .eq("lesson_id", LESSON_ID)
            .order("created_at", desc=False)
            .limit(100)
            .execute()
            .data
        ) or []

        return rows, None

    except Exception as exc:
        log_failure("Grammar history load", exc)
        return (
            [],
            "Grammar practice records could not be loaded from Supabase.",
        )


def start_new_attempt(user_id, history):
    s = st.session_state
    owner = f"user:{user_id}" if user_id else "guest"

    attempts = [
        record.get("attempt")
        for record in history
        if isinstance(record, dict)
    ]

    if s.get("final_challenge_owner") == owner:
        attempts.append(s.get("final_challenge_attempt"))

    last_attempt = max(
        (
            attempt
            for attempt in attempts
            if type(attempt) is int and attempt > 0
        ),
        default=0,
    )

    s.final_challenge_answers = {}
    s.final_challenge_index = 0
    s.final_challenge_submitted = False
    s.final_challenge_result = None
    s.final_challenge_attempt = last_attempt + 1
    s.final_challenge_epoch = uuid4().hex
    s.final_challenge_owner = owner
    s.final_challenge_supabase_saved = False
    s.final_challenge_save_message = ""


def navigate(path):
    try:
        st.switch_page(path)
    except StreamlitAPIException:
        st.warning(
            "Page unavailable. Check the filename or use the app navigation."
        )


def render_final_challenge_section(user_history, owner):
    st.header("🏆 Final Challenge")

    if not user_history:
        st.info(
            "No completed Final Challenge yet. "
            "Complete the challenge to see your results."
        )
        return

    recent = list(reversed(user_history))

    labels = [
        (
            f"Attempt {record.get('attempt', '—')} · "
            f"{format_date(record.get('submitted_at'))} · "
            f"{record.get('total_score', 0)}/"
            f"{record.get('total_questions', 10)}"
        )
        for record in recent
    ]

    selected = st.selectbox(
        "Select an attempt",
        range(len(recent)),
        format_func=lambda i: labels[i],
        key=f"my_results_attempt_{owner}_{len(recent)}",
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

    if (
        isinstance(score, (int, float))
        and isinstance(total, (int, float))
        and total > 0
    ):
        ratio = max(0.0, min(1.0, score / total))
        st.progress(ratio, text=f"Final score: {ratio:.0%}")

    st.caption(
        "Submitted: " + format_date(result.get("submitted_at"))
    )

    with st.expander(
        "Review answers and explanations",
        expanded=False,
    ):
        if not review_matches(result):
            st.warning(
                "This attempt cannot be matched to the current question bank. "
                "Its saved scores are shown, but answer review is unavailable."
            )
        else:
            answers = result["answers"]

            for (
                qid,
                question,
                _,
                correct,
                explanation,
            ) in REVIEW_ITEMS:
                label = (
                    "Grammar " if qid.startswith("g") else "Reading "
                ) + qid[1:]

                chosen = answers[qid]
                is_correct = chosen == correct
                status = "✅ Correct" if is_correct else "❌ Incorrect"

                st.markdown(f"**{label}** · {status}")
                st.markdown(question)
                st.write("Your answer:", chosen)

                if not is_correct:
                    st.write("Correct answer:", correct)

                st.caption(explanation)
                st.divider()

    st.subheader("Challenge History")

    rows = [
        {
            "Attempt": record.get("attempt", "—"),
            "Date": format_date(record.get("submitted_at")),
            "Grammar": (
                f"{record.get('grammar_score', 0)} / {grammar_total}"
            ),
            "Reading": (
                f"{record.get('reading_score', 0)} / {reading_total}"
            ),
            "Total": (
                f"{record.get('total_score', 0)} / "
                f"{record.get('total_questions', 10)}"
            ),
        }
        for record in recent
    ]

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )


def render_grammar_history(grammar_history, user_id):
    st.divider()
    st.header("🧩 Grammar Practice History")
    st.caption(
        "Quick Grammar Check scores from the Grammar page, "
        "separate from Final Challenge scores."
    )

    if not user_id:
        st.info(
            "Grammar practice history is available after signing in."
        )
        return

    if not grammar_history:
        st.info("No saved Grammar Quick Quiz scores yet.")
        return

    rows = [
        {
            "Date": format_date(record.get("created_at")),
            "Score": (
                f"{record.get('score', 0)} / "
                f"{record.get('total', 100)}"
            ),
        }
        for record in reversed(grammar_history)
    ]

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )


def render_reading_history(reading_history):
    st.divider()
    st.header("📖 Reading Check History")
    st.caption(
        "Practice scores from Reading Time, "
        "separate from Final Challenge scores."
    )

    if not reading_history:
        st.info("No completed Reading Check yet.")
        return

    rows = [
        {
            "Date": format_date(record.get("completed_at")),
            "Score": (
                f"{record.get('score', 0)} / "
                f"{record.get('total', 5)}"
            ),
            "Percentage": f"{record.get('percentage', 0)}%",
        }
        for record in reversed(reading_history)
    ]

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True,
    )


def render_my_results():
    user_id = get_user_id()
    owner = user_id or "guest"

    user_history, final_error = load_final_challenge_history(user_id)
    reading_history, reading_error = load_reading_history(user_id)
    grammar_history, grammar_error = load_grammar_history(user_id)

    st.caption("✈️ Birthday English Trip · Lesson 5")
    st.title("📊 My Results")
    st.caption(
        "Signed-in user · Supabase history"
        if user_id
        else "Guest mode · current session"
    )

    errors = [
        message
        for message in (
            final_error,
            reading_error,
            grammar_error,
        )
        if message
    ]

    if errors:
        with st.expander("⚠️ Storage connection notice", expanded=True):
            for message in errors:
                st.warning(message)

    render_final_challenge_section(user_history, owner)
    render_grammar_history(grammar_history, user_id)
    render_reading_history(reading_history)

    if user_id and not errors:
        st.success(
            "Your saved Grammar, Reading, and Final Challenge records "
            "are being loaded from Supabase."
        )
    elif user_id:
        st.caption(
            "Signed-in mode: Supabase is used when available. "
            "Current-session results remain visible as a fallback."
        )
    else:
        st.caption(
            "Guest mode: results are stored only in the current Streamlit session. "
            "Sign in from Home to save future results permanently."
        )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🔄 Try Again" if user_history else "▶ Start Challenge",
            type="primary",
            use_container_width=True,
            key="my_results_retry",
        ):
            start_new_attempt(
                user_id,
                user_history,
            )
            navigate(CHALLENGE_PAGE)

    with col2:
        if st.button(
            "🏠 Back to Home",
            use_container_width=True,
            key="my_results_home",
        ):
            navigate(HOME_PAGE)


if __name__ == "__main__":
    render_my_results()
