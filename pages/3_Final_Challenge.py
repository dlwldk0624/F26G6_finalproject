
from datetime import datetime, timezone
from uuid import uuid4

import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
RESULTS_PAGE = "pages/4_My_Results.py"


# =========================================================
# 1. ORIGINAL READING PASSAGE
# =========================================================

READING_PASSAGE = """
It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.

At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”

The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”

At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.

In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”

Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”
""".strip()


# =========================================================
# 2. LEARNING FOCUS 1: GRAMMAR QUESTIONS
# =========================================================

GRAMMAR_QUESTIONS = [
    {
        "id": "g1",
        "skill": "When questions",
        "question": (
            "Choose the best question word.\n\n"
            "A: ______ is the school concert?  \n"
            "B: It’s on June 18th."
        ),
        "options": [
            "Why",
            "When",
            "Where",
            "What",
        ],
        "answer": "When",
        "explanation": (
            "When asks about a time or date."
        ),
    },
    {
        "id": "g2",
        "skill": "Why / Because",
        "question": (
            "Complete the dialogue.\n\n"
            "A: Why do you like birthday parties?  \n"
            "B: ______ I can spend time with my friends."
        ),
        "options": [
            "When",
            "Where",
            "Because",
            "What",
        ],
        "answer": "Because",
        "explanation": (
            "Because introduces a reason."
        ),
    },
    {
        "id": "g3",
        "skill": "Dates and ordinal numbers",
        "question": (
            "Which sentence is grammatically correct?"
        ),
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
        "question": (
            "What is the correct ordinal form of 12?"
        ),
        "options": [
            "12nd",
            "12th",
            "12rd",
            "12st",
        ],
        "answer": "12th",
        "explanation": (
            "The ordinal form of 12 is twelfth (12th)."
        ),
    },
    {
        "id": "g5",
        "skill": "Prepositions of time",
        "question": (
            "Choose the correct preposition.\n\n"
            "Our class party is ______ September 8th."
        ),
        "options": [
            "in",
            "at",
            "from",
            "on",
        ],
        "answer": "on",
        "explanation": (
            "Use on when saying that an event "
            "happens on a specific date."
        ),
    },
]


# =========================================================
# 3. LEARNING FOCUS 2: READING QUESTIONS
# =========================================================

READING_QUESTIONS = [
    {
        "id": "r1",
        "skill": "Skimming",
        "question": (
            "Which sentence best summarizes the story?"
        ),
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
            "The whole story describes birthday traditions "
            "shared by Hajun’s friends."
        ),
    },
    {
        "id": "r2",
        "skill": "Scanning",
        "question": (
            "Who brings the long noodles at lunch?"
        ),
        "options": [
            "Lena",
            "Diego",
            "Mei",
        ],
        "answer": "Mei",
        "explanation": (
            "Paragraph 4: At lunch, Mei brings "
            "a big bowl of long noodles."
        ),
    },
    {
        "id": "r3",
        "skill": "Scanning",
        "question": (
            "What does Lucas do in the evening?"
        ),
        "options": [
            "He pulls Hajun’s ear.",
            "He hangs a piñata.",
            "He brings seaweed soup.",
        ],
        "answer": "He pulls Hajun’s ear.",
        "explanation": (
            "Paragraph 5: Lucas gently pulls Hajun’s ear."
        ),
    },
    {
        "id": "r4",
        "skill": "Reading Comprehension",
        "question": (
            "Why does seaweed soup remind Hajun of his mom?"
        ),
        "options": [
            "Because his mom makes long noodles.",
            "Because his mom works at the camp.",
            "Because mothers eat it after they have a baby.",
        ],
        "answer": (
            "Because mothers eat it after they have a baby."
        ),
        "explanation": (
            "Paragraph 3 explains the connection "
            "between seaweed soup and mothers."
        ),
    },
    {
        "id": "r5",
        "skill": "Reading Comprehension",
        "question": (
            "Why does Lena finally say "
            "‘Happy birthday’ to Hajun?"
        ),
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


# =========================================================
# 4. USER INFORMATION
# Supports dictionaries and Supabase User objects
# =========================================================

def get_user_id():

    user = st.session_state.get("user")

    uid = (
        user.get("id")
        if isinstance(user, dict)
        else getattr(user, "id", None)
    )

    return str(uid) if uid else None


# =========================================================
# 5. SESSION STATE MANAGEMENT
# =========================================================

def reset_attempt(attempt=1):

    s = st.session_state

    s.final_challenge_answers = {}
    s.final_challenge_index = 0
    s.final_challenge_submitted = False
    s.final_challenge_result = None
    s.final_challenge_attempt = attempt
    s.final_challenge_epoch = uuid4().hex


def initialize_state(user_id):

    s = st.session_state

    owner = (
        f"user:{user_id}"
        if user_id
        else "guest"
    )

    # Reset the challenge when the active account changes.

    if s.get("final_challenge_owner") != owner:

        reset_attempt()

        s.final_challenge_owner = owner

    elif "final_challenge_epoch" not in s:

        reset_attempt()

    # Preserve the existing My Results history format.
    # Only expose records belonging to the active user.
    # Switching accounts discards previous in-session records.

    s.challenge_results_history = [
        record
        for record in s.get(
            "challenge_results_history",
            []
        )
        if (
            isinstance(record, dict)
            and record.get("user_id") == user_id
        )
    ]


# =========================================================
# 6. ANSWER MANAGEMENT
# =========================================================

def store_answer(question_id, widget_key):

    s = st.session_state

    if s.final_challenge_submitted:

        return

    value = s.get(widget_key)

    if value is None:

        s.final_challenge_answers.pop(
            question_id,
            None
        )

    else:

        s.final_challenge_answers[
            question_id
        ] = value


def missing_questions(answers):

    return [
        q
        for q in ALL_QUESTIONS
        if answers.get(q["id"]) not in q["options"]
    ]


# =========================================================
# 7. SCORE CALCULATION
# =========================================================

def build_result(answers, user_id, attempt):

    # Prevent incomplete submissions.

    if missing_questions(answers):

        raise ValueError(
            "All questions must be answered before submission."
        )

    grammar_score = sum(
        answers.get(q["id"]) == q["answer"]
        for q in GRAMMAR_QUESTIONS
    )

    reading_score = sum(
        answers.get(q["id"]) == q["answer"]
        for q in READING_QUESTIONS
    )

    result = {
        "lesson_id": LESSON_ID,

        "grammar_score": grammar_score,

        "reading_score": reading_score,

        "total_score": (
            grammar_score + reading_score
        ),

        "total_questions": len(ALL_QUESTIONS),

        "answers": {
            q["id"]: answers[q["id"]]
            for q in ALL_QUESTIONS
        },

        "submitted_at": datetime.now(
            timezone.utc
        ).isoformat(timespec="seconds"),

        "attempt": attempt,

        "attempt_id": str(uuid4()),

        "user_id": user_id,
    }

    return result


# =========================================================
# 8. FINAL RESULT SCREEN
# =========================================================

def show_result(result):

    st.header("🎉 Challenge complete!")

    grammar_total = len(GRAMMAR_QUESTIONS)

    reading_total = len(READING_QUESTIONS)

    total_questions = result["total_questions"]

    # -----------------------------------------------------
    # Score summary
    # -----------------------------------------------------

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Grammar",
        f"{result['grammar_score']} / {grammar_total}"
    )

    c2.metric(
        "Reading",
        f"{result['reading_score']} / {reading_total}"
    )

    c3.metric(
        "Total",
        f"{result['total_score']} / {total_questions}"
    )

    ratio = (
        result["total_score"]
        / total_questions
    )

    st.progress(
        ratio,
        text=f"Final score: {ratio:.0%}"
    )

    # -----------------------------------------------------
    # Final feedback
    # -----------------------------------------------------

    if ratio == 1:

        st.success(
            "Excellent! You got every question right!"
        )

    elif ratio >= 0.6:

        st.markdown(
            "### 👍 Good job! Review any questions you missed."
        )

    else:

        st.markdown(
            "### 💪 Keep practicing! "
            "Review the Grammar and Reading lessons, "
            "then try again."
        )

    # -----------------------------------------------------
    # Answer review
    # -----------------------------------------------------

    with st.expander(
        "Review answers and explanations"
    ):

        for i, q in enumerate(
            ALL_QUESTIONS,
            1
        ):

            chosen = result["answers"].get(
                q["id"]
            )

            st.markdown(
                f"**Question {i} · {q['skill']}**"
            )

            st.markdown(q["question"])

            if chosen == q["answer"]:

                st.success(
                    f"Correct: {chosen}"
                )

            else:

                st.error(
                    f"Your answer: {chosen}"
                )

                st.write(
                    f"Correct answer: {q['answer']}"
                )

            st.caption(
                q["explanation"]
            )

            st.divider()

    # -----------------------------------------------------
    # Result storage notice
    # -----------------------------------------------------

    st.caption(
        "Your result is stored in this Streamlit session only. "
        "Permanent database saving is not configured."
    )

    # -----------------------------------------------------
    # Retake / My Results
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🔄 Retake Challenge",
            type="primary",
            use_container_width=True,
            key="fc_retake",
        ):

            reset_attempt(
                st.session_state.final_challenge_attempt + 1
            )

            st.rerun()

    with col2:

        if st.button(
            "📊 View My Results",
            use_container_width=True,
            key="fc_results",
        ):

            try:

                st.switch_page(
                    RESULTS_PAGE
                )

            except StreamlitAPIException:

                st.warning(
                    "My Results is not available at the "
                    "configured page path. Open it from "
                    "the app navigation if available."
                )


# =========================================================
# 9. MAIN FINAL CHALLENGE APPLICATION
# =========================================================

def render_final_challenge():

    user_id = get_user_id()

    initialize_state(user_id)

    s = st.session_state

    total = len(ALL_QUESTIONS)

    # -----------------------------------------------------
    # Page header
    # -----------------------------------------------------

    st.caption(
        "✈️ Birthday English Trip · Lesson 5"
    )

    st.title(
        "🏆 Final Challenge"
    )

    st.write(
        f"Complete {len(GRAMMAR_QUESTIONS)} Grammar "
        f"and {len(READING_QUESTIONS)} Reading questions. "
        "Each question is worth one point. "
        "Feedback appears after submission."
    )

    st.caption(
        f"Attempt {s.final_challenge_attempt}"
    )

    # -----------------------------------------------------
    # Display results after submission
    # -----------------------------------------------------

    if (
        s.final_challenge_submitted
        and s.final_challenge_result is not None
    ):

        show_result(
            s.final_challenge_result
        )

        return

    # -----------------------------------------------------
    # Current question
    # -----------------------------------------------------

    idx = max(
        0,
        min(
            s.final_challenge_index,
            total - 1
        )
    )

    s.final_challenge_index = idx

    current = ALL_QUESTIONS[idx]

    # -----------------------------------------------------
    # Progress based on actual answers
    # -----------------------------------------------------

    answered = (
        total
        - len(
            missing_questions(
                s.final_challenge_answers
            )
        )
    )

    st.progress(
        answered / total,
        text=f"{answered} / {total} answers selected"
    )

    st.caption(
        f"Question {idx + 1} of {total}"
    )

    # -----------------------------------------------------
    # Grammar section
    # -----------------------------------------------------

    if idx < len(GRAMMAR_QUESTIONS):

        st.header("🧩 Grammar")

        st.caption(
            f"Grammar · Question {idx + 1} "
            f"of {len(GRAMMAR_QUESTIONS)}"
        )

    # -----------------------------------------------------
    # Reading section
    # -----------------------------------------------------

    else:

        st.header("📖 Reading")

        reading_index = (
            idx
            - len(GRAMMAR_QUESTIONS)
            + 1
        )

        st.caption(
            f"Reading · Question {reading_index} "
            f"of {len(READING_QUESTIONS)}"
        )

        # The original passage remains available
        # throughout all Reading questions.

        with st.expander(
            "Read the original passage",
            expanded=True
        ):

            for paragraph in READING_PASSAGE.split(
                "\n\n"
            ):

                st.markdown(paragraph)

    # -----------------------------------------------------
    # Question card
    # -----------------------------------------------------

    with st.container(border=True):

        st.markdown(
            f"#### Question {idx + 1}"
        )

        st.markdown(
            current["question"]
        )

        # Do not reveal Grammar skill labels
        # that could give away the correct answer.

        if idx >= len(GRAMMAR_QUESTIONS):

            st.caption(
                f"Reading skill: {current['skill']}"
            )

        # Unique widget key for each attempt and question.

        widget_key = (
            f"fc_{s.final_challenge_epoch}_"
            f"{current['id']}"
        )

        previous = s.final_challenge_answers.get(
            current["id"]
        )

        # Restore previously selected answers
        # when students return to an earlier question.

        if widget_key not in s:

            s[widget_key] = (
                previous
                if previous in current["options"]
                else None
            )

        st.radio(
            "Choose one answer:",
            current["options"],
            index=None,
            key=widget_key,
            label_visibility="collapsed",
            on_change=store_answer,
            args=(
                current["id"],
                widget_key
            ),
        )

    # -----------------------------------------------------
    # Question navigation
    # -----------------------------------------------------

    nav_left, nav_mid, nav_right = st.columns(
        [1, 2, 1]
    )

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

        st.caption(
            f"{answered} / {total} answers selected"
        )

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

    # =====================================================
    # 10. FINAL SUBMISSION
    # =====================================================

    if idx == total - 1:

        missing = missing_questions(
            s.final_challenge_answers
        )

        # -------------------------------------------------
        # Check unanswered questions
        # -------------------------------------------------

        if missing:

            st.warning(
                "Please answer all questions before submitting. "
                f"{len(missing)} question(s) left."
            )

            if st.button(
                "Go to first unanswered question",
                key="fc_missing",
            ):

                s.final_challenge_index = (
                    ALL_QUESTIONS.index(
                        missing[0]
                    )
                )

                st.rerun()

        # -------------------------------------------------
        # Submit Challenge
        # -------------------------------------------------

        if st.button(
            "✅ Submit Challenge",
            type="primary",
            disabled=bool(missing),
            use_container_width=True,
            key="fc_submit",
        ):

            # Prevent duplicate or incomplete submissions.

            if (
                not s.final_challenge_submitted
                and not missing_questions(
                    s.final_challenge_answers
                )
            ):

                result = build_result(
                    s.final_challenge_answers,
                    user_id,
                    s.final_challenge_attempt
                )

                # Store the result using the existing
                # My Results session-state structure.

                s.challenge_results_history.append(
                    result
                )

                s.final_challenge_result = result

                s.final_challenge_submitted = True

                st.rerun()


# =========================================================
# 11. RUN FINAL CHALLENGE PAGE
# =========================================================

if __name__ == "__main__":

    render_final_challenge()
