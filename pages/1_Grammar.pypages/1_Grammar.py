import streamlit as st

st.set_page_config(
    page_title="1 Grammar | Lesson 5",
    page_icon="📘",
    layout="wide",
)

st.title("📘 Grammar: Happy Birthday Around the World (Lesson 5)")
st.caption("Middle School Grade 1 · Wh- Questions (When / What / Why) & Ordinals / Dates")

st.markdown(
    """
    Use the sidebar to move between **1 Grammar**, **2 Grammar Wh Questions**,
    **3 Grammar Ordinals Dates**, and **4 Teacher Guide**.
    """
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Focus 1: Wh- Questions (When / What / Why)")
    st.markdown(
        """
        - **When** asks about time or date: *When is your birthday?* — *It's on July 15th.*
        - **What** asks about things or actions: *What do you do on your birthday?* — *I have a party.*
        - **Why** asks for a reason (answered with **Because**): *Why do you eat seaweed soup?* — *Because it reminds us of our moms.*
        """
    )
    st.page_link("pages/2_Grammar_Wh_Questions.py", label="Go to Wh- Questions Practice ->", icon="❓")

with col2:
    st.subheader("Focus 2: Ordinal Numbers & Dates")
    st.markdown(
        """
        - Use **ordinal numbers** for order and dates (*1st / first, 2nd / second, 3rd / third, 5th / fifth, 12th / twelfth, 21st / twenty-first*).
        - Say and write dates with **on + Month + Ordinal** (e.g., *on July 15th*, *on May 3rd*).
        """
    )
    st.page_link("pages/3_Grammar_Ordinals_Dates.py", label="Go to Ordinals & Dates Studio ->", icon="📅")

st.divider()
st.page_link("pages/4_Teacher_Guide.py", label="Open Teacher Guide & Checklist ->", icon="👩‍🏫")
