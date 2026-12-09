# 반드시 파일 상단에 있어야 함
from datetime import datetime
import streamlit as st


# =========================================================
# Submitted Result Screen
# =========================================================

if st.session_state.get("final_challenge_submitted", False):

    result = st.session_state.get("final_challenge_result")

    if result:

        total_score = result.get("total_score", 0)

        st.subheader("🎉 Challenge Complete!")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Grammar",
                f"{result.get('grammar_score', 0)} / 5",
            )

        with col2:
            st.metric(
                "Reading",
                f"{result.get('reading_score', 0)} / 5",
            )

        with col3:
            st.metric(
                "Total",
                f"{total_score} / 10",
            )

        if total_score == 10:
            st.markdown(
                "### 🎉 Excellent! You completed the challenge perfectly!"
            )

        elif total_score >= 6:
            st.markdown(
                "### 👍 Good job! Review any questions you missed."
            )

        else:
            st.markdown(
                "### 💪 Keep practicing! "
                "Review the Grammar and Reading lessons, then try again."
            )

        st.caption(
            "Your result is currently stored in this browser session. "
            "Permanent database saving is not configured in the supplied project files."
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "🔄 Retake Challenge",
                type="primary",
                use_container_width=True,
            ):

                st.session_state.final_challenge_answers = {}
                st.session_state.final_challenge_index = 0
                st.session_state.final_challenge_submitted = False
                st.session_state.final_challenge_result = None
                st.session_state.final_challenge_attempt += 1

                st.rerun()

        with col2:

            if st.button(
                "📊 View My Results",
                use_container_width=True,
            ):

                st.switch_page(
                    "pages/4_My_Results.py"
                )

    st.stop()


# =========================================================
# Current Question / Progress
# =========================================================

idx = st.session_state.final_challenge_index

idx = max(
    0,
    min(
        idx,
        len(ALL_QUESTIONS) - 1,
    ),
)

st.session_state.final_challenge_index = idx

current = ALL_QUESTIONS[idx]

answered = len(
    st.session_state.final_challenge_answers
)


st.progress(
    (idx + 1) / len(ALL_QUESTIONS),
    text=(
        f"Question {idx + 1} of {len(ALL_QUESTIONS)} "
        f"· {answered} answered"
    ),
)


# =========================================================
# Section Information
# =========================================================

if idx < len(GRAMMAR_QUESTIONS):

    section_name = "Grammar"

    section_count = (
        f"Grammar · Question {idx + 1} "
        f"of {len(GRAMMAR_QUESTIONS)}"
    )

else:

    section_name = "Reading"

    reading_question_number = (
        idx - len(GRAMMAR_QUESTIONS) + 1
    )

    section_count = (
        f"Reading · Question {reading_question_number} "
        f"of {len(READING_QUESTIONS)}"
    )


section_icon = (
    "🧩"
    if section_name == "Grammar"
    else "📖"
)

st.markdown(
    f"### {section_icon} {section_name}"
)

st.caption(
    section_count
)


# =========================================================
# Reading Passage
# =========================================================

if section_name == "Reading":

    with st.container(
        border=True
    ):

        st.markdown(
            "**Read the passage and answer the questions.**"
        )

        st.write(
            READING_PASSAGE
        )


# =========================================================
# Question Card
# =========================================================

with st.container(
    border=True
):

    st.markdown(
        f"#### Question {idx + 1}"
    )

    st.markdown(
        current["question"]
    )

    if current.get("skill"):

        st.caption(
            f"Reading skill: {current['skill']}"
        )

    previous_answer = (
        st.session_state
        .final_challenge_answers
        .get(current["id"])
    )

    if previous_answer in current["options"]:

        default_index = (
            current["options"]
            .index(previous_answer)
        )

    else:

        default_index = None


    selected = st.radio(
        "Choose one answer:",
        current["options"],
        index=default_index,
        key=(
            f"challenge_"
            f"{st.session_state.final_challenge_attempt}_"
            f"{current['id']}"
        ),
        label_visibility="collapsed",
    )


    if selected is not None:

        st.session_state.final_challenge_answers[
            current["id"]
        ] = selected


# =========================================================
# Previous / Next Navigation
# =========================================================

nav_left, nav_mid, nav_right = st.columns(
    [1, 2, 1]
)


with nav_left:

    if st.button(
        "← Previous",
        disabled=(idx == 0),
        use_container_width=True,
    ):

        st.session_state.final_challenge_index -= 1

        st.rerun()


with nav_mid:

    current_answered = len(
        st.session_state.final_challenge_answers
    )

    st.caption(
        f"{current_answered} / "
        f"{len(ALL_QUESTIONS)} answers selected",
        text_alignment="center",
    )


with nav_right:

    if idx < len(ALL_QUESTIONS) - 1:

        if st.button(
            "Next →",
            type="primary",
            use_container_width=True,
        ):

            st.session_state.final_challenge_index += 1

            st.rerun()


# =========================================================
# Submit Challenge
# =========================================================

st.divider()


if idx == len(ALL_QUESTIONS) - 1:

    missing = [
        question
        for question in ALL_QUESTIONS
        if question["id"]
        not in st.session_state.final_challenge_answers
    ]


    if missing:

        st.warning(
            "Please answer all questions before submitting. "
            f"{len(missing)} question(s) left."
        )


    if st.button(
        "✅ Submit Challenge",
        type="primary",
        disabled=bool(missing),
        use_container_width=True,
    ):

        grammar_score = sum(
            st.session_state.final_challenge_answers.get(
                question["id"]
            )
            == question["answer"]
            for question in GRAMMAR_QUESTIONS
        )


        reading_score = sum(
            st.session_state.final_challenge_answers.get(
                question["id"]
            )
            == question["answer"]
            for question in READING_QUESTIONS
        )


        result = {
            "lesson_id": LESSON_ID,

            "grammar_score": int(
                grammar_score
            ),

            "reading_score": int(
                reading_score
            ),

            "total_score": int(
                grammar_score
                + reading_score
            ),

            "total_questions": len(
                ALL_QUESTIONS
            ),

            "answers": dict(
                st.session_state.final_challenge_answers
            ),

            "submitted_at": datetime.now().isoformat(
                timespec="seconds"
            ),

            "attempt": (
                st.session_state.final_challenge_attempt
            ),

            "user_id": (
                user.get("id")
                if isinstance(user, dict)
                else None
            ),
        }


        history = st.session_state.get(
            "challenge_results_history",
            [],
        )

        history.append(
            result
        )

        st.session_state.challenge_results_history = (
            history
        )

        st.session_state.final_challenge_result = (
            result
        )

        st.session_state.final_challenge_submitted = (
            True
        )

        st.rerun()
