import logging
from datetime import datetime, timezone
from uuid import uuid4

import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
RESULTS_PAGE = "pages/4_My_Results.py"
FINAL_RESULTS_TABLE = "final_challenge_results"
logger = logging.getLogger(__name__)

READING_PASSAGE = """
It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.

At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”

The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”

At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.

In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”

Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”
""".strip()

GRAMMAR_QUESTIONS = [
    {
        "id": "g1",
        "skill": "When questions",
        "question": (
            "Choose the best question word.\n\n"
            "A: ______ is the school concert?  \n"
            "B: It’s on June 18th."
        ),
        "options": ["Why", "When", "Where", "What"],
        "answer": "When",
        "explanation": "When asks about a time or date.",
    },
    {
        "id": "g2",
        "skill": "Why / Because",
        "question": (
            "Complete the dialogue.\n\n"
            "A: Why do you like birthday parties?  \n"
            "B: ______ I can spend time with my friends."
        ),
        "options": ["When", "Where", "Because", "What"],
        "answer": "Because",
        "explanation": "Because introduces a reason.",
    },
    {
        "id": "g3",
        "skill": "Dates and ordinal numbers",
        "question": "Which sentence is grammatically correct?",
        "options": [
            "The party is on October 21th.",
            "The party is in October 21st.",
            "The party is at October 21nd.",
            "The party is on October 21st.",
        ],
        "answer": "The party is on October 21st.",
        "explanation": (
            "Use on for an event on a specific date. "
            "The ordinal form of 21 is 21st."
        ),
    },
    {
        "id": "g4",
        "skill": "Ordinal numbers",
        "question": "What is the correct ordinal form of 12?",
        "options": ["12nd", "12th", "12rd", "12st"],
        "answer": "12th",
        "explanation": "The ordinal form of 12 is twelfth (12th).",
    },
    {
        "id": "g5",
        "skill": "Prepositions of time",
        "question": (
            "Choose the correct preposition.\n\n"
            "Our class party is ______ September 8th."
        ),
        "options": ["in", "at", "from", "on"],
        "answer": "on",
        "explanation": (
            "Use on when saying that an event happens on a specific date."
        ),
    },
]

READING_QUESTIONS = [
    {
        "id": "r1",
        "skill": "Skimming",
        "question": "Which sentence best summarizes the story?",
        "options": [
            "Hajun learns how to prepare food for a camp dinner.",
            "Hajun enjoys a birthday celebration with traditions from five countries.",
            "Hajun and his friends travel to five countries.",
        ],
        "answer": (
            "Hajun enjoys a birthday celebration "
            "with traditions from five countries."
        ),
        "explanation": (
            "The whole story describes birthday traditions shared by Hajun’s friends."
        ),
    },
    {
        "id": "r2",
        "skill": "Scanning",
        "question": "Who brings the long noodles at lunch?",
        "options": ["Lena", "Diego", "Mei"],
        "answer": "Mei",
        "explanation": "Paragraph 4: At lunch, Mei brings a big bowl of long noodles.",
    },
    {
        "id": "r3",
        "skill": "Scanning",
        "question": "What does Lucas do in the evening?",
        "options": [
            "He pulls Hajun’s ear.",
            "He hangs a piñata.",
            "He brings seaweed soup.",
        ],
        "answer": "He pulls Hajun’s ear.",
        "explanation": "Paragraph 5: Lucas gently pulls Hajun’s ear.",
    },
    {
        "id": "r4",
        "skill": "Reading Comprehension",
        "question": "Why does seaweed soup remind Hajun of his mom?",
        "options": [
            "Because his mom makes long noodles.",
            "Because his mom works at the camp.",
            "Because mothers eat it after they have a baby.",
        ],
        "answer": "Because mothers eat it after they have a baby.",
        "explanation": (
            "Paragraph 3 explains the connection between seaweed soup and mothers."
        ),
    },
    {
        "id": "r5",
        "skill": "Reading Comprehension",
        "question": "Why does Lena finally say ‘Happy birthday’ to Hajun?",
        "options": [
            "Because it is now his birthday.",
            "Because she thinks early greetings bring good luck.",
            "Because Hajun is leaving the camp.",
        ],
        "answer": "Because it is now his birthday.",
        "explanation": (
            "Paragraph 2 explains why Lena wants to wait. "
            "In paragraph 6, it is already Hajun’s birthday."
        ),
    },
]

ALL_QUESTIONS = GRAMMAR_QUESTIONS + READING_QUESTIONS


def get_user_id():
    user = st.session_state.get("user")
    uid = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    return str(uid) if uid else None


def get_supabase_client(user_id):
    client = st.session_state.get("supabase_client")
    if not client or not user_id:
        raise RuntimeError("Sign in from Home before saving your result.")

    session = client.auth.get_session()
    if not session or not session.user or str(session.user.id) != str(user_id):
        raise RuntimeError("Your sign-in session has expired. Sign in again from Home.")

    return client


def log_failure(action, exc):
    logger.warning("%s failed (%s)", action, type(exc).__name__)


def save_final_challenge_result(result):
    try:
        client = get_supabase_client(result["user_id"])

        fields = (
            "attempt_id",
            "user_id",
            "lesson_id",
            "grammar_score",
            "reading_score",
            "total_score",
            "total_questions",
            "answers",
            "attempt",
            "submitted_at",
        )

        payload = {field: result[field] for field in fields}

        client.table(FINAL_RESULTS_TABLE).upsert(
            payload,
            on_conflict="attempt_id",
            ignore_duplicates=True,
        ).execute()

        rows = (
            client.table(FINAL_RESULTS_TABLE)
            .select(
                "attempt_id,grammar_score,reading_score,"
                "total_score,total_questions"
            )
            .eq("user_id", result["user_id"])
            .eq("lesson_id", result["lesson_id"])
            .eq("attempt_id", result["attempt_id"])
            .limit(1)
            .execute()
            .data
        )

        if not rows:
            raise RuntimeError("Saved result could not be confirmed.")

        saved = rows[0]
        expected = {
            "grammar_score": result["grammar_score"],
            "reading_score": result["reading_score"],
            "total_score": result["total_score"],
            "total_questions": result["total_questions"],
        }

        for key, value in expected.items():
            if saved.get(key) != value:
                raise RuntimeError("Saved result does not match the submitted result.")

        return True, "Your Final Challenge result was saved to Supabase!"

    except Exception as exc:
        log_failure("Final Challenge result save", exc)
        return (
            False,
            "Your score is still available in this session, but it could not be "
            "saved to Supabase. Check your sign-in or database connection.",
        )


def reset_attempt(attempt=1):
    s = st.session_state
    s.final_challenge_answers = {}
    s.final_challenge_index = 0
    s.final_challenge_submitted = False
    s.final_challenge_result = None
    s.final_challenge_attempt = attempt
    s.final_challenge_epoch = uuid4().hex
    s.final_challenge_supabase_saved = False
    s.final_challenge_save_message = ""


def initialize_state(user_id):
    s = st.session_state
    owner = f"user:{user_id}" if user_id else "guest"

    if s.get("final_challenge_owner") != owner:
        reset_attempt()
        s.final_challenge_owner = owner
    elif "final_challenge_epoch" not in s:
        reset_attempt()

    s.challenge_results_history = [
        record
        for record in s.get("challenge_results_history", [])
        if isinstance(record, dict) and record.get("user_id") == user_id
    ]


def store_answer(question_id, widget_key):
    s = st.session_state

    if s.final_challenge_submitted:
        return

    value = s.get(widget_key)

    if value is None:
        s.final_challenge_answers.pop(question_id, None)
    else:
        s.final_challenge_answers[question_id] = value


def missing_questions(answers):
    return [
        q
        for q in ALL_QUESTIONS
        if answers.get(q["id"]) not in q["options"]
    ]


def build_result(answers, user_id, attempt):
    if missing_questions(answers):
        raise ValueError("All questions must be answered before submission.")

    grammar_score = sum(
        answers.get(q["id"]) == q["answer"] for q in GRAMMAR_QUESTIONS
    )
    reading_score = sum(
        answers.get(q["id"]) == q["answer"] for q in READING_QUESTIONS
    )

    return {
        "lesson_id": LESSON_ID,
        "grammar_score": grammar_score,
        "reading_score": reading_score,
        "total_score": grammar_score + reading_score,
        "total_questions": len(ALL_QUESTIONS),
        "answers": {q["id"]: answers[q["id"]] for q in ALL_QUESTIONS},
        "submitted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "attempt": attempt,
        "attempt_id": str(uuid4()),
        "user_id": user_id,
    }


def append_session_result(result):
    history = st.session_state.setdefault("challenge_results_history", [])

    if not any(
        isinstance(record, dict)
        and record.get("attempt_id") == result["attempt_id"]
        for record in history
    ):
        history.append(result)


def show_result(result):
    st.header("🎉 Challenge complete!")

    grammar_total = len(GRAMMAR_QUESTIONS)
    reading_total = len(READING_QUESTIONS)
    total_questions = result["total_questions"]

    c1, c2, c3 = st.columns(3)
    c1.metric("Grammar", f"{result['grammar_score']} / {grammar_total}")
    c2.metric("Reading", f"{result['reading_score']} / {reading_total}")
    c3.metric("Total", f"{result['total_score']} / {total_questions}")

    ratio = result["total_score"] / total_questions
    st.progress(ratio, text=f"Final score: {ratio:.0%}")

    if ratio == 1:
        st.success("Excellent! You got every question right!")
    elif ratio >= 0.6:
        st.markdown("### 👍 Good job! Review any questions you missed.")
    else:
        st.markdown(
            "### 💪 Keep practicing! Review the Grammar and Reading lessons, "
            "then try again."
        )

    with st.expander("Review answers and explanations"):
        for i, q in enumerate(ALL_QUESTIONS, 1):
            chosen = result["answers"].get(q["id"])

            st.markdown(f"**Question {i} · {q['skill']}**")
            st.markdown(q["question"])

            if chosen == q["answer"]:
                st.success(f"Correct: {chosen}")
            else:
                st.error(f"Your answer: {chosen}")
                st.write(f"Correct answer: {q['answer']}")

            st.caption(q["explanation"])
            st.divider()

    if result.get("user_id"):
        if st.session_state.get("final_challenge_supabase_saved"):
            st.success(
                st.session_state.get(
                    "final_challenge_save_message",
                    "Your result was saved to Supabase!",
                )
            )
        else:
            st.warning(
                st.session_state.get(
                    "final_challenge_save_message",
                    "Your result is available in this session, but it was not "
                    "saved to Supabase.",
                )
            )
    else:
        st.caption(
            "Guest mode: this result is stored in this Streamlit session only. "
            "Sign in from Home to save future results permanently."
        )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🔄 Retake Challenge",
            type="primary",
            use_container_width=True,
            key="fc_retake",
        ):
            reset_attempt(st.session_state.final_challenge_attempt + 1)
            st.rerun()

    with col2:
        if st.button(
            "📊 View My Results",
            use_container_width=True,
            key="fc_results",
        ):
            try:
                st.switch_page(RESULTS_PAGE)
            except StreamlitAPIException:
                st.warning(
                    "My Results is not available at the configured page path. "
                    "Open it from the app navigation if available."
                )


def render_final_challenge():
    user_id = get_user_id()
    initialize_state(user_id)

    s = st.session_state
    total = len(ALL_QUESTIONS)

    st.caption("✈️ Birthday English Trip · Lesson 5")
    st.title("🏆 Final Challenge")
    st.write(
        f"Complete {len(GRAMMAR_QUESTIONS)} Grammar "
        f"and {len(READING_QUESTIONS)} Reading questions. "
        "Each question is worth one point. Feedback appears after submission."
    )
    st.caption(f"Attempt {s.final_challenge_attempt}")

    if s.final_challenge_submitted and s.final_challenge_result is not None:
        show_result(s.final_challenge_result)
        return

    idx = max(0, min(s.final_challenge_index, total - 1))
    s.final_challenge_index = idx
    current = ALL_QUESTIONS[idx]

    answered = total - len(missing_questions(s.final_challenge_answers))
    st.progress(
        answered / total,
        text=f"{answered} / {total} answers selected",
    )
    st.caption(f"Question {idx + 1} of {total}")

    if idx < len(GRAMMAR_QUESTIONS):
        st.header("🧩 Grammar")
        st.caption(
            f"Grammar · Question {idx + 1} of {len(GRAMMAR_QUESTIONS)}"
        )
    else:
        st.header("📖 Reading")
        reading_index = idx - len(GRAMMAR_QUESTIONS) + 1
        st.caption(
            f"Reading · Question {reading_index} of {len(READING_QUESTIONS)}"
        )

        with st.expander("Read the original passage", expanded=True):
            for paragraph in READING_PASSAGE.split("\n\n"):
                st.markdown(paragraph)

    with st.container(border=True):
        st.markdown(f"#### Question {idx + 1}")
        st.markdown(current["question"])

        if idx >= len(GRAMMAR_QUESTIONS):
            st.caption(f"Reading skill: {current['skill']}")

        widget_key = f"fc_{s.final_challenge_epoch}_{current['id']}"
        previous = s.final_challenge_answers.get(current["id"])

        if widget_key not in s:
            s[widget_key] = previous if previous in current["options"] else None

        st.radio(
            "Choose one answer:",
            current["options"],
            index=None,
            key=widget_key,
            label_visibility="collapsed",
            on_change=store_answer,
            args=(current["id"], widget_key),
        )

    nav_left, nav_mid, nav_right = st.columns([1, 2, 1])

    with nav_left:
        if st.button(
            "← Previous",
            disabled=idx == 0,
            use_container_width=True,
            key="fc_prev",
        ):
            s.final_challenge_index -= 1
            st.rerun()

    with nav_mid:
        st.caption(f"{answered} / {total} answers selected")

    with nav_right:
        if idx < total - 1:
            if st.button(
                "Next →",
                type="primary",
                use_container_width=True,
                key="fc_next",
            ):
                s.final_challenge_index += 1
                st.rerun()

    st.divider()

    if idx == total - 1:
        missing = missing_questions(s.final_challenge_answers)

        if missing:
            st.warning(
                "Please answer all questions before submitting. "
                f"{len(missing)} question(s) left."
            )

            if st.button(
                "Go to first unanswered question",
                key="fc_missing",
            ):
                s.final_challenge_index = ALL_QUESTIONS.index(missing[0])
                st.rerun()

        if st.button(
            "✅ Submit Challenge",
            type="primary",
            disabled=bool(missing),
            use_container_width=True,
            key="fc_submit",
        ):
            if (
                not s.final_challenge_submitted
                and not missing_questions(s.final_challenge_answers)
            ):
                result = build_result(
                    s.final_challenge_answers,
                    user_id,
                    s.final_challenge_attempt,
                )

                append_session_result(result)

                if user_id:
                    ok, msg = save_final_challenge_result(result)
                    s.final_challenge_supabase_saved = ok
                    s.final_challenge_save_message = msg
                else:
                    s.final_challenge_supabase_saved = False
                    s.final_challenge_save_message = ""

                s.final_challenge_result = result
                s.final_challenge_submitted = True
                st.rerun()


if __name__ == "__main__":
    render_final_challenge()
