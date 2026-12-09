















import streamlit as st
from supabase import create_client

LESSON_ID = "Lesson 5"

# ---------------------------------------------------------
# Supabase connection (no utils/ folder required)
# ---------------------------------------------------------
GRAMMAR_NOTES_TABLE = "grammar_notes"
GRAMMAR_SCORES_TABLE = "grammar_scores"


def get_supabase_client():
    """
    Return a Supabase client using Streamlit Secrets.

    Expected Streamlit Secrets:
    SUPABASE_URL = "..."
    SUPABASE_KEY = "..."
    """
    if "supabase_client" in st.session_state:
        return st.session_state["supabase_client"]

    try:
        client = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_KEY"],
        )
        st.session_state["supabase_client"] = client
        return client
    except Exception:
        return None


def load_grammar_note(user_id, lesson_id):
    client = get_supabase_client()

    if client is None:
        return None

    try:
        response = (
            client.table(GRAMMAR_NOTES_TABLE)
            .select("rule_summary, custom_examples")
            .eq("user_id", user_id)
            .eq("lesson_id", lesson_id)
            .limit(1)
            .execute()
        )

        if response.data:
            return response.data[0]

        return None

    except Exception:
        return None


def save_grammar_note(
    user_id,
    lesson_id,
    rule_summary,
    custom_examples,
):
    client = get_supabase_client()

    if client is None:
        return (
            False,
            "Supabase is not connected. Please check Streamlit Secrets.",
        )

    try:
        existing = (
            client.table(GRAMMAR_NOTES_TABLE)
            .select("*")
            .eq("user_id", user_id)
            .eq("lesson_id", lesson_id)
            .limit(1)
            .execute()
        )

        payload = {
            "user_id": user_id,
            "lesson_id": lesson_id,
            "rule_summary": rule_summary,
            "custom_examples": custom_examples,
        }

        if existing.data:
            (
                client.table(GRAMMAR_NOTES_TABLE)
                .update(payload)
                .eq("user_id", user_id)
                .eq("lesson_id", lesson_id)
                .execute()
            )

        else:
            (
                client.table(GRAMMAR_NOTES_TABLE)
                .insert(payload)
                .execute()
            )

        return (
            True,
            "Your grammar notes were saved to Supabase!",
        )

    except Exception as e:
        return (
            False,
            f"Could not save the grammar notes: {e}",
        )


def save_grammar_score(
    user_id,
    lesson_id,
    score,
    total,
):
    client = get_supabase_client()

    if client is None:
        return (
            False,
            "Supabase is not connected. Please check Streamlit Secrets.",
        )

    try:
        payload = {
            "user_id": user_id,
            "lesson_id": lesson_id,
            "score": score,
            "total": total,
        }

        (
            client.table(GRAMMAR_SCORES_TABLE)
            .insert(payload)
            .execute()
        )

        return (
            True,
            "Your grammar score was saved to Supabase!",
        )

    except Exception as e:
        return (
            False,
            f"Could not save the grammar score: {e}",
        )


def load_grammar_scores(
    user_id,
    lesson_id,
):
    client = get_supabase_client()

    if client is None:
        return []

    try:
        response = (
            client.table(GRAMMAR_SCORES_TABLE)
            .select("score, total, created_at")
            .eq("user_id", user_id)
            .eq("lesson_id", lesson_id)
            .order(
                "created_at",
                desc=True,
            )
            .limit(5)
            .execute()
        )

        return response.data or []

    except Exception:
        return []


# ---------------------------------------------------------
# 0. State Initialization & Full-Screen Mode
# ---------------------------------------------------------

if "grammar_fullscreen" not in st.session_state:
    st.session_state["grammar_fullscreen"] = False

if "quiz_attempt" not in st.session_state:
    st.session_state["quiz_attempt"] = 1


header_col1, header_col2 = st.columns(
    [4, 1.4]
)

with header_col1:

    st.title(
        "🧩 Grammar: Language Focus"
    )

    st.caption(
        "Lesson 5 · Happy Birthday Around the World | "
        "Key Structures: When / Why ~ Because / Dates & Ordinal Numbers"
    )


with header_col2:

    st.write("")

    btn_label = (
        "🗗 Exit Full Screen"
        if st.session_state["grammar_fullscreen"]
        else "🖥️ Full Screen Mode"
    )

    if st.button(
        btn_label,
        use_container_width=True,
        type="secondary",
    ):
        st.session_state["grammar_fullscreen"] = (
            not st.session_state["grammar_fullscreen"]
        )

        st.rerun()


if st.session_state["grammar_fullscreen"]:

    st.markdown(
        """
        <style>
            [data-testid="stSidebar"] {
                display: none !important;
            }

            [data-testid="stSidebarCollapsedControl"] {
                display: none !important;
            }

            header[data-testid="stHeader"] {
                visibility: hidden;
                height: 0px;
            }

            .block-container {
                max-width: 1200px !important;
                padding-top: 1.5rem !important;
                padding-left: 2rem !important;
                padding-right: 2rem !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        "🖥️ **Full Screen Focus Mode** is active. "
        "Click **Exit Full Screen** at the top right "
        "to restore the sidebar."
    )


user = st.session_state.get("user")


tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1️⃣ Observe & Discover",
        "2️⃣ Grammar Video",
        "3️⃣ My Rules & Examples",
        "4️⃣ Quick Mini Quiz",
    ]
)


# =========================================================
# Step 1: Observe Examples & Discover Patterns (Inductive)
# =========================================================

with tab1:

    st.subheader(
        "🔍 Step 1: Observe the Examples and Discover the Rules!"
    )

    st.markdown(
        "Before looking at any grammar rules, study the "
        "**highlighted words** below and see what patterns "
        "you can notice on your own."
    )

    col_obs1, col_obs2 = st.columns(2)

    with col_obs1:

        with st.container(
            border=True
        ):

            st.markdown(
                "#### 📌 Observation Card A: "
                "Asking & Answering (`When` / `Why`)"
            )

            st.markdown(
                """
                * **A:** :blue[**When**] is your birthday?  
                  **B:** It’s on July 15th.

                * **A:** :blue[**When**] is the school festival?  
                  **B:** It’s on October 24th.

                * **A:** :orange[**Why**] do you eat seaweed soup?  
                  **B:** :green[**Because**] it reminds us of our moms.

                * **A:** :orange[**Why**] do you eat long noodles?  
                  **B:** :green[**Because**] we wish for a long life.
                """
            )

            st.divider()

            q_a1 = st.radio(
                "Question 1) Which question word comes at the start "
                "when asking about a time or date?",
                [
                    "Choose an answer",
                    "Why",
                    "When",
                    "Where",
                ],
                key="obs_q1",
            )

            if q_a1 == "When":

                st.success(
                    "Spot on! We use **When** at the beginning "
                    "of a question to ask about a time or date."
                )

            elif q_a1 != "Choose an answer":

                st.warning(
                    "Look closely at the first word of the questions "
                    "whose answers are dates "
                    "(July 15th, October 24th)."
                )


            q_a2 = st.radio(
                "Question 2) When someone asks a 'Why ~?' question, "
                "how does the answer usually begin?",
                [
                    "Choose an answer",
                    "It's on ~",
                    "Because ~",
                    "Happy ~",
                ],
                key="obs_q2",
            )

            if q_a2 == "Because ~":

                st.success(
                    "Exactly! When a question starts with **Why**, "
                    "we answer with **Because + subject + verb**."
                )

            elif q_a2 != "Choose an answer":

                st.warning(
                    "Check the green word at the beginning "
                    "of the answers to the 'Why' questions!"
                )


    with col_obs2:

        with st.container(
            border=True
        ):

            st.markdown(
                "#### 📌 Observation Card B: Dates & Ordinal Numbers "
                "(`on` + Month + Ordinal)"
            )

            st.markdown(
                """
                * My birthday is :violet[**on**] May :red[**3rd**].
                * It’s :violet[**on**] March :red[**2nd**].
                * Tomorrow is July :red[**15th**].
                * Hangul Day is :violet[**on**] October :red[**9th**].
                * Christmas Eve is :violet[**on**] December :red[**24th**].
                * Today is January :red[**1st**].
                """
            )

            st.divider()

            q_b1 = st.radio(
                "Question 3) Which preposition comes right before "
                "a specific date (month + day)?",
                [
                    "Choose an answer",
                    "in",
                    "at",
                    "on",
                ],
                key="obs_q3",
            )

            if q_b1 == "on":

                st.success(
                    "Correct! We use the preposition **on** "
                    "before specific dates (month + day)."
                )

            elif q_b1 != "Choose an answer":

                st.warning(
                    "Look at the two-letter word highlighted "
                    "in purple before the months!"
                )


            q_b2 = st.radio(
                "Question 4) What pattern do you notice in the "
                "number endings (1st, 2nd, 3rd, 24th)?",
                [
                    "Choose an answer",
                    "Every number always ends with -th.",
                    "1 takes -st, 2 takes -nd, 3 takes -rd "
                    "(except 11, 12, 13), and most others take -th.",
                    "We put 'the' in front and add nothing to the number.",
                ],
                key="obs_q4",
            )

            if q_b2.startswith(
                "1 takes -st"
            ):

                st.success(
                    "Great observation! Dates use **ordinal numbers** "
                    "(1st, 2nd, 3rd, 15th, 24th, etc.) to show order."
                )

            elif q_b2 != "Choose an answer":

                st.warning(
                    "Compare the endings of 1st, 2nd, and 3rd "
                    "with 9th, 15th, and 24th!"
                )


    with st.expander(
        "💡 Check the Rules You Discovered "
        "(Open after answering all 4 questions)"
    ):

        st.markdown(
            """
            1. **`When` Questions**: Put `When` at the beginning of a question to ask about time or dates. *(e.g., `When is your birthday?`)*

            2. **`Why ~? / Because ~.`**: Use `Why` to ask for a reason, and reply with `Because + subject + verb` to give the reason.

            3. **Dates & Ordinal Numbers**: Say and write specific dates using **`on + Month + Ordinal Number`**.
               - Numbers ending in 1, 2, or 3 (except 11, 12, and 13): `1st (first)`, `2nd (second)`, `3rd (third)`, `21st (twenty-first)`, `22nd (twenty-second)`
               - Most other numbers: add `-th` (`4th`, `9th`, `15th`, `24th`)
            """
        )


# =========================================================
# Step 2: Short Grammar Explanation Video
# =========================================================

with tab2:

    st.subheader(
        "🎬 Step 2: Confirm with a Short Grammar Video"
    )

    st.markdown(
        "Watch the short explanation video and review the summary "
        "card to confirm the rules you found in Step 1."
    )

    vid_col, note_col = st.columns(
        [1.4, 1]
    )

    with vid_col:

        st.video(
            "https://www.youtube.com/watch?v=t0Q2otsqC4I"
        )

        st.caption(
            "Note: Replace the YouTube URL in "
            "`pages/1_Grammar.py` with your own lesson video link."
        )


    with note_col:

        with st.container(
            border=True
        ):

            st.markdown(
                "#### 📋 Quick Grammar Reference"
            )

            st.markdown(
                """
                **1. Question Words: `When` & `Why`**

                - **When** is your birthday? *(asking about time/date)*  
                  → It’s **on July 15th**.

                - **Why** do you eat seaweed soup? *(asking for a reason)*  
                  → **Because** it reminds us of our moms.

                **2. Dates & Ordinal Numbers**

                - Specific dates: **`on` + Month + Ordinal** *(Use `in` for a month alone, e.g., `in July`)*

                - Spelling tips for ordinals:
                  - `1st` (first), `2nd` (second), `3rd` (third)
                  - `5th` (**fifth**), `8th` (**eighth**), `9th` (**ninth**)
                  - `12th` (**twelfth**), `20th` (**twentieth**)
                  - `24th` (twenty-**fourth**)
                """
            )


# =========================================================
# Step 3: Student's Own Rule Summary & Custom Examples
# =========================================================

with tab3:

    st.subheader(
        "✍️ Step 3: Summarize the Rules & Write Your Own Examples"
    )

    st.markdown(
        "Explain what you learned in your own words, "
        "then create your own sentences using your birthday "
        "or favorite holidays."
    )

    saved_rule = ""
    saved_examples = ""

    if user:

        existing_note = load_grammar_note(
            user["id"],
            LESSON_ID,
        )

        if existing_note:

            saved_rule = existing_note.get(
                "rule_summary",
                "",
            )

            saved_examples = existing_note.get(
                "custom_examples",
                "",
            )

    else:

        saved_rule = st.session_state.get(
            "local_rule_summary",
            "",
        )

        saved_examples = st.session_state.get(
            "local_custom_examples",
            "",
        )


    with st.form(
        "student_grammar_note_form"
    ):

        rule_input = st.text_area(
            "1. Summarize the grammar rules in your own words:",
            value=saved_rule,
            height=110,
            placeholder=(
                "Example: Use 'When' to ask about dates, "
                "and answer with 'on + Month + ordinal number "
                "(1st, 2nd, 3rd, 24th)'. Use 'Why' to ask for "
                "reasons and start the answer with 'Because'."
            ),
        )

        st.markdown(
            "**2. Write your own English examples** "
            "(Write 2–3 sentences or a short dialogue)"
        )

        st.caption(
            "Tip: Use `When is ~? / It's on ~.` and "
            "`Why do you ~? / Because ~.`"
        )

        example_input = st.text_area(
            "My Example Sentences:",
            value=saved_examples,
            height=140,
            placeholder=(
                "Example:\n"
                "A: When is your birthday?\n"
                "B: It's on November 24th.\n"
                "A: Why do you like winter?\n"
                "B: Because I can make a snowman."
            ),
        )

        submitted_note = st.form_submit_button(
            "💾 Save My Grammar Notes",
            type="primary",
        )

        if submitted_note:

            if (
                not rule_input.strip()
                and not example_input.strip()
            ):

                st.warning(
                    "Please write a rule summary "
                    "or at least one example before saving."
                )

            else:

                if user:

                    ok, msg = save_grammar_note(
                        user["id"],
                        LESSON_ID,
                        rule_input,
                        example_input,
                    )

                    if ok:
                        st.success(msg)

                    else:
                        st.error(msg)

                else:

                    st.session_state[
                        "local_rule_summary"
                    ] = rule_input

                    st.session_state[
                        "local_custom_examples"
                    ] = example_input

                    st.info(
                        "You are in **guest mode**, so your notes "
                        "are saved in this browser session only. "
                        "Sign in on the sidebar to save permanently "
                        "to **Supabase**!"
                    )


# =========================================================
# Step 4: Short Quiz
# =========================================================

with tab4:

    st.subheader(
        "📝 Step 4: Quick Grammar Check (5 Questions)"
    )

    st.markdown(
        "Choose an answer to see **instant feedback and a short "
        "explanation**. Check your score, retry anytime, "
        "or save your score when signed in!"
    )

    QUIZ_DATA = [
        {
            "id": "q1",
            "question": (
                "1. Choose the best word to complete the dialogue.\n\n"
                "**A:** _________ is your sister's birthday?  \n"
                "**B:** It’s on April 2nd."
            ),
            "options": [
                "Why",
                "When",
                "Where",
                "What",
            ],
            "answer": "When",
            "explanation": (
                "The answer gives a date ('It's on April 2nd'), "
                "so **When** is the correct question word."
            ),
        },
        {
            "id": "q2",
            "question": (
                "2. Choose the correct pair for blanks (A) and (B).\n\n"
                "**A:** **(A)** do you eat cake on your birthday?  \n"
                "**B:** **(B)** it is sweet and delicious!"
            ),
            "options": [
                "(A) When - (B) Because",
                "(A) Why - (B) So",
                "(A) Why - (B) Because",
                "(A) What - (B) Because",
            ],
            "answer": "(A) Why - (B) Because",
            "explanation": (
                "Use **Why** to ask for a reason, and begin "
                "the answer with **Because**."
            ),
        },
        {
            "id": "q3",
            "question": (
                "3. Which sentence is grammatically correct?"
            ),
            "options": [
                "My birthday is in August 3.",
                "My birthday is on August 3th.",
                "My birthday is on August 3rd.",
                "My birthday is at August 3nd.",
            ],
            "answer": (
                "My birthday is on August 3rd."
            ),
            "explanation": (
                "Use the preposition **on** before a specific date, "
                "and write the ordinal form of 3 as **3rd** (third)."
            ),
        },
        {
            "id": "q4",
            "question": (
                "4. Which number and ordinal pair is **incorrect**?"
            ),
            "options": [
                "1 - 1st",
                "2 - 2nd",
                "12 - 12nd",
                "24 - 24th",
            ],
            "answer": "12 - 12nd",
            "explanation": (
                "The ordinal form of 12 is **twelfth (12th)**. "
                "Numbers ending in 2 take -nd (2nd, 22nd, 32nd), "
                "except 12 which takes -th."
            ),
        },
        {
            "id": "q5",
            "question": (
                "5. Choose the best words to fill in the blanks.\n\n"
                "Christmas is _________ December _________."
            ),
            "options": [
                "in - 25th",
                "on - 25th",
                "on - 25rd",
                "at - 25st",
            ],
            "answer": "on - 25th",
            "explanation": (
                "Use **on** before a specific date, and write "
                "25 in ordinal form as **25th** (twenty-fifth)."
            ),
        },
    ]


    attempt = st.session_state[
        "quiz_attempt"
    ]

    correct_count = 0
    answered_count = 0


    for item in QUIZ_DATA:

        with st.container(
            border=True
        ):

            st.markdown(
                item["question"]
            )

            choice = st.radio(
                "Select an option:",
                item["options"],
                index=None,
                key=(
                    f"{item['id']}_attempt_{attempt}"
                ),
                label_visibility="collapsed",
            )

            if choice is not None:

                answered_count += 1

                if choice == item["answer"]:

                    correct_count += 1

                    st.success(
                        f"⭕ Correct! — "
                        f"{item['explanation']}"
                    )

                else:

                    st.error(
                        f"❌ Incorrect. "
                        f"(Correct answer: **{item['answer']}**) "
                        f"— {item['explanation']}"
                    )


    st.divider()


    score_col1, score_col2 = st.columns(
        [2, 1]
    )

    total_q = len(
        QUIZ_DATA
    )

    score_100 = int(
        (
            correct_count
            / total_q
        )
        * 100
    )


    with score_col1:

        st.metric(
            label=(
                f"Progress & Score "
                f"({answered_count}/{total_q} answered)"
            ),
            value=(
                f"{score_100} pts "
                f"({correct_count} / {total_q} correct)"
            ),
        )


    with score_col2:

        st.write("")

        if st.button(
            "🔄 Retry Quiz",
            use_container_width=True,
        ):

            st.session_state[
                "quiz_attempt"
            ] += 1

            st.session_state.pop(
                "score_saved_for_attempt",
                None,
            )

            st.rerun()


    if answered_count == total_q:

        if score_100 == 100:

            st.balloons()

            st.success(
                "🎉 Perfect score! You mastered all "
                "the Lesson 5 grammar points!"
            )

        elif score_100 >= 60:

            st.info(
                "👍 Good job! Review the explanations "
                "for any questions you missed."
            )

        else:

            st.warning(
                "💪 Review Step 1 and Step 2, "
                "then give the quiz another try!"
            )


        if user:

            already_saved = (
                st.session_state.get(
                    "score_saved_for_attempt"
                )
                == attempt
            )

            if st.button(
                (
                    "✅ Score Saved"
                    if already_saved
                    else "☁️ Save Score to Supabase"
                ),
                type="primary",
                disabled=already_saved,
            ):

                ok, msg = save_grammar_score(
                    user["id"],
                    LESSON_ID,
                    score_100,
                    100,
                )

                if ok:

                    st.session_state[
                        "score_saved_for_attempt"
                    ] = attempt

                    st.success(msg)

                else:

                    st.error(msg)

        else:

            st.caption(
                "💡 Sign in on the sidebar to save "
                "your quiz scores to Supabase."
            )


    if user:

        history = load_grammar_scores(
            user["id"],
            LESSON_ID,
        )

        if history:

            with st.expander(
                "📊 My Recent Quiz Scores (Supabase)"
            ):

                for idx, rec in enumerate(
                    history,
                    start=1,
                ):

                    date_str = (
                        rec.get(
                            "created_at",
                            "",
                        )[:10]
                    )

                    st.write(
                        f"{idx}. "
                        f"**{rec.get('score', 0)} pts** "
                        f"/ {rec.get('total', 100)} pts "
                        f"*(Date: {date_str})*"
                    )



