        st.markdown("### 👍 Good job! Review any questions you missed.")
    else:
        st.markdown("### 💪 Keep practicing! Review the Grammar and Reading lessons, then try again.")

    st.caption("Your result is currently stored in this browser session. Permanent database saving is not configured in the supplied project files.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Retake Challenge", type="primary", use_container_width=True):
            st.session_state.final_challenge_answers = {}
            st.session_state.final_challenge_index = 0
            st.session_state.final_challenge_submitted = False
            st.session_state.final_challenge_result = None
            st.session_state.final_challenge_attempt += 1
            st.rerun()
    with col2:
        if st.button("📊 View My Results", use_container_width=True):
            st.switch_page("pages/4_My_Results.py")
    st.stop()

# Current question / progress
idx = st.session_state.final_challenge_index
idx = max(0, min(idx, len(ALL_QUESTIONS) - 1))
st.session_state.final_challenge_index = idx
current = ALL_QUESTIONS[idx]
answered = len(st.session_state.final_challenge_answers)

st.progress((idx + 1) / len(ALL_QUESTIONS), text=f"Question {idx + 1} of {len(ALL_QUESTIONS)} · {answered} answered")

if idx < len(GRAMMAR_QUESTIONS):
    section_name = "Grammar"
    section_count = f"Grammar · Question {idx + 1} of 5"
else:
    section_name = "Reading"
    section_count = f"Reading · Question {idx - len(GRAMMAR_QUESTIONS) + 1} of 5"

st.markdown(f"### {('🧩' if section_name == 'Grammar' else '📖')} {section_name}")
st.caption(section_count)

if section_name == "Reading":
    with st.container(border=True):
        st.markdown("**Read the passage and answer the questions.**")
        st.write(READING_PASSAGE)
    st.caption("Teacher note: This short passage and its questions are provisional. Replace them with the actual Reading lesson material when reading.html is available.")

with st.container(border=True):
    st.markdown(f"#### Question {idx + 1}")
    st.markdown(current["question"])
    if current.get("skill"):
        st.caption(f"Reading skill: {current['skill']}")
    previous_answer = st.session_state.final_challenge_answers.get(current["id"])
    try:
        default_index = current["options"].index(previous_answer) if previous_answer in current["options"] else None
    except ValueError:
        default_index = None
    selected = st.radio(
        "Choose one answer:",
        current["options"],
        index=default_index,
        key=f"challenge_{st.session_state.final_challenge_attempt}_{current['id']}",
        label_visibility="collapsed",
    )
    if selected is not None:
        st.session_state.final_challenge_answers[current["id"]] = selected

nav_left, nav_mid, nav_right = st.columns([1, 2, 1])
with nav_left:
    if st.button("← Previous", disabled=(idx == 0), use_container_width=True):
        st.session_state.final_challenge_index -= 1
        st.rerun()
with nav_mid:
    st.caption(f"{answered} / {len(ALL_QUESTIONS)} answers selected", text_align="center")
with nav_right:
    if idx < len(ALL_QUESTIONS) - 1:
        if st.button("Next →", type="primary", use_container_width=True):
            st.session_state.final_challenge_index += 1
            st.rerun()

st.divider()
if idx == len(ALL_QUESTIONS) - 1:
    missing = [q for q in ALL_QUESTIONS if q["id"] not in st.session_state.final_challenge_answers]
    if missing:
        st.warning(f"Please answer all questions before submitting. {len(missing)} question(s) left.")
    if st.button("✅ Submit Challenge", type="primary", disabled=bool(missing), use_container_width=True):
        grammar_score = sum(
            st.session_state.final_challenge_answers.get(q["id"]) == q["answer"]
            for q in GRAMMAR_QUESTIONS
        )
        reading_score = sum(
            st.session_state.final_challenge_answers.get(q["id"]) == q["answer"]
            for q in READING_QUESTIONS
        )
        result = {
            "lesson_id": LESSON_ID,
            "grammar_score": int(grammar_score),
            "reading_score": int(reading_score),
            "total_score": int(grammar_score + reading_score),
            "total_questions": len(ALL_QUESTIONS),
            "answers": dict(st.session_state.final_challenge_answers),
            "submitted_at": datetime.now().isoformat(timespec="seconds"),
            "attempt": st.session_state.final_challenge_attempt,
            "user_id": user.get("id") if isinstance(user, dict) else None,
        }
        history = st.session_state.get("challenge_results_history", [])
        history.append(result)
        st.session_state.challenge_results_history = history
        st.session_state.final_challenge_result = result
        st.session_state.final_challenge_submitted = True
        st.rerun()
