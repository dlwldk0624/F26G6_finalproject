import streamlit as st
from supabase import create_client

LESSON_ID = "Lesson 5"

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
