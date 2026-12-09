import logging
from uuid import uuid4

import streamlit as st

LESSON_ID = "Lesson 5"
GRAMMAR_NOTES_TABLE = "grammar_notes"
GRAMMAR_SCORES_TABLE = "grammar_scores"
logger = logging.getLogger(__name__)


def get_supabase_client(user_id):
    client = st.session_state.get("supabase_client")
    if not client or not user_id:
        raise RuntimeError("Sign in from Home before saving your work.")
    session = client.auth.get_session()
    if not session or not session.user or str(session.user.id) != str(user_id):
        raise RuntimeError("Your sign-in session has expired. Sign in again from Home.")
    return client


def log_failure(action, exc):
    logger.warning("%s failed (%s)", action, type(exc).__name__)


def load_grammar_note(user_id, lesson_id):
    client = get_supabase_client(user_id)
    response = (client.table(GRAMMAR_NOTES_TABLE)
                .select("rule_summary,custom_examples")
                .eq("user_id", user_id).eq("lesson_id", lesson_id)
                .limit(1).execute())
    return response.data[0] if response.data else None


def save_grammar_note(user_id, lesson_id, rule_summary, custom_examples):
    try:
        client = get_supabase_client(user_id)
        payload = dict(user_id=user_id, lesson_id=lesson_id,
                       rule_summary=rule_summary, custom_examples=custom_examples)
        response = client.table(GRAMMAR_NOTES_TABLE).upsert(
            payload, on_conflict="user_id,lesson_id").execute()
        if not response.data:
            raise RuntimeError("No saved row returned")
        return True, "Your grammar notes were saved to Supabase!"
    except Exception as exc:
        log_failure("Grammar note save", exc)
        return False, "Could not save your notes. Check your sign-in or database connection and try again."


def save_grammar_score(user_id, lesson_id, score, total, attempt_id):
    try:
        client = get_supabase_client(user_id)
        payload = dict(user_id=user_id, lesson_id=lesson_id,
                       score=score, total=total, attempt_id=attempt_id)
        client.table(GRAMMAR_SCORES_TABLE).upsert(
            payload, on_conflict="attempt_id", ignore_duplicates=True).execute()
        rows = (client.table(GRAMMAR_SCORES_TABLE).select("score,total")
                .eq("user_id", user_id).eq("lesson_id", lesson_id)
                .eq("attempt_id", attempt_id).limit(1).execute().data)
        if not rows or rows[0]["score"] != score or rows[0]["total"] != total:
            raise RuntimeError("Score could not be confirmed")
        return True, "Your grammar score was saved to Supabase!"
    except Exception as exc:
        log_failure("Grammar score save", exc)
        return False, "Could not confirm your saved score. Check your sign-in or connection and try again."


def load_grammar_scores(user_id, lesson_id):
    client = get_supabase_client(user_id)
    response = (client.table(GRAMMAR_SCORES_TABLE).select("score,total,created_at")
                .eq("user_id", user_id).eq("lesson_id", lesson_id)
                .order("created_at", desc=True).limit(5).execute())
    return response.data or []


def render_grammar():
    user = st.session_state.get("user")
    user_id = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    user_id = str(user_id) if user_id else None
    user = {"id": user_id} if user_id else None
    owner = user_id or "guest"
    if st.session_state.get("grammar_owner") != owner:
        for key in list(st.session_state.keys()):
            if key.startswith("grammar_"):
                del st.session_state[key]
        st.session_state["grammar_owner"] = owner

    st.session_state.setdefault("grammar_attempt_id", str(uuid4()))
    st.session_state.setdefault("grammar_answers", {})

    if "grammar_fullscreen" not in st.session_state:
        st.session_state["grammar_fullscreen"] = False

    if "grammar_quiz_attempt" not in st.session_state:
        st.session_state["grammar_quiz_attempt"] = 1
