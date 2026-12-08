    # Question bank is intentionally repeated here so the results page can
    # explain answers without relying on imports from another Streamlit page.
    review_items = [
        ("Grammar 1", "When", "Use When to ask about a time or date."),
        ("Grammar 2", "Because", "Use Because + subject + verb to give a reason."),
        ("Grammar 3", "My birthday is on August 3rd.", "Use on + Month + Ordinal Number for a specific date."),
        ("Grammar 4", "12th", "12 is written twelfth (12th)."),
        ("Grammar 5", "on", "Use on before a specific date."),
        ("Reading 1", "The meaning of some birthday foods", "The main idea covers the meaning of the birthday foods."),
        ("Reading 2", "Because it reminds them of their moms.", "This detail is stated directly in the passage."),
        ("Reading 3", "A long life", "The passage says long noodles express a wish for a long life."),
        ("Reading 4", "Birthday Foods and Their Meanings", "This title summarizes the whole passage."),
        ("Reading 5", "Birthday food can express wishes or memories.", "The examples connect food with a memory and a wish."),
    ]
    for i, (label, correct, explanation) in enumerate(review_items, start=1):
        qid = f"g{i}" if i <= 5 else f"r{i-5}"
        selected = answers.get(qid, "Not answered")
        is_correct = selected == correct
        st.markdown(f"**{label}** · {'✅ Correct' if is_correct else '❌ Incorrect'}")
        st.write(f"Your answer: {selected}")
        if not is_correct:
            st.write(f"Correct answer: **{correct}**")
        st.caption(explanation)
        if i != len(review_items):
            st.divider()

st.subheader("Challenge History")
history_rows = []
for item in user_history:
    history_rows.append(
        {
            "Attempt": item.get("attempt", "-"),
            "Date": item.get("submitted_at", "")[:19].replace("T", " "),
            "Grammar": f"{item.get('grammar_score', 0)} / 5",
            "Reading": f"{item.get('reading_score', 0)} / 5",
            "Total": f"{item.get('total_score', 0)} / 10",
        }
    )
st.dataframe(pd.DataFrame(history_rows), use_container_width=True, hide_index=True)

st.caption("Storage note: This version keeps results in Streamlit session state. Supabase saving can be added when the project's utils/supabase_client.py and database schema are provided.")

col1, col2 = st.columns(2)
with col1:
    if st.button("🔄 Try Again", type="primary", use_container_width=True):
        st.switch_page("pages/3_Final_Challenge.py")
with col2:
    if st.button("🏠 Back to Home", use_container_width=True):
        st.switch_page("app.py")

