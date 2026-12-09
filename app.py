
import base64
import json
import logging
from pathlib import Path

import streamlit as st
from streamlit.errors import StreamlitAPIException
from supabase import create_client


st.set_page_config(
    page_title="Lesson 5: Happy Birthday Around the World",
    page_icon="🎂",
    layout="wide",
)


logger = logging.getLogger(__name__)
APP_DIR = Path(__file__).resolve().parent

GRAMMAR_PAGES = (
    "pages/1_Grammar.py",
    "pages/grammar.py"
)


def is_privileged_key(key):

    if key.startswith("sb_secret_"):
        return True

    try:
        payload = key.split(".")[1]

        decoded = base64.urlsafe_b64decode(
            payload + "=" * (-len(payload) % 4)
        )

        return json.loads(decoded).get("role") == "service_role"

    except (IndexError, ValueError, TypeError, AttributeError):
        return False


def get_supabase_client():

    client = st.session_state.get("supabase_client")

    if client is not None:
        return client

    try:

        url = str(st.secrets["SUPABASE_URL"]).strip()
        key = str(st.secrets["SUPABASE_KEY"]).strip()

        if not url or not key:
            raise ValueError("Missing Supabase configuration")

        if is_privileged_key(key):

            logger.warning(
                "Use a publishable or anon key for student accounts."
            )

            return None

        client = create_client(url, key)

        st.session_state["supabase_client"] = client

        return client

    except Exception as exc:

        logger.warning(
            "Supabase setup failed (%s)",
            type(exc).__name__
        )

        return None


def reset_account_state(client=None, user=None):

    st.session_state.clear()

    st.session_state["user"] = user

    if client is not None:

        st.session_state["supabase_client"] = client


def activate_account(client, response):

    reset_account_state(
        client=client,
        user={
            "id": str(response.user.id),
            "email": response.user.email,
        },
    )


def sign_in(email, password):

    email = email.strip()

    if not email or not password:

        return False, "Please enter your email and password."

    client = get_supabase_client()

    if client is None:

        return False, (
            "Student accounts are unavailable. "
            "Please use guest mode."
        )

    try:

        response = client.auth.sign_in_with_password(
            {
                "email": email,
                "password": password
            }
        )

        if response.user and response.session:

            activate_account(client, response)

            return True, "Successfully signed in!"

        st.session_state.pop(
            "supabase_client",
            None
        )

        return False, "Sign in failed. Please try again."

    except Exception as exc:

        st.session_state.pop(
            "supabase_client",
            None
        )

        logger.warning(
            "Sign in failed (%s)",
            type(exc).__name__
        )

        return False, (
            "Sign in failed. Check your email, "
            "password, and email confirmation."
        )


def sign_up(email, password):

    email = email.strip()

    if not email or not password:

        return False, "Please enter your email and password."

    if len(password) < 6:

        return False, (
            "Password must contain at least 6 characters."
        )

    client = get_supabase_client()

    if client is None:

        return False, (
            "Student accounts are unavailable. "
            "Please use guest mode."
        )

    try:

        response = client.auth.sign_up(
            {
                "email": email,
                "password": password
            }
        )

        if response.user and response.session:

            activate_account(client, response)

            return True, (
                "Account created. You are now signed in!"
            )

        if response.user:

            return True, (
                "Check your email for a confirmation link "
                "if required. Then sign in with your "
                "email and password."
            )

        st.session_state.pop(
            "supabase_client",
            None
        )

        return False, "Sign up failed. Please try again."

    except Exception as exc:

        st.session_state.pop(
            "supabase_client",
            None
        )

        logger.warning(
            "Sign up failed (%s)",
            type(exc).__name__
        )

        return False, (
            "Sign up failed. Check your email "
            "and password requirements."
        )


def sign_out():

    client = st.session_state.get(
        "supabase_client"
    )

    remote_ok = True

    try:

        if client is not None:

            client.auth.sign_out(
                {"scope": "local"}
            )

    except Exception as exc:

        remote_ok = False

        logger.warning(
            "Sign out failed (%s)",
            type(exc).__name__
        )

    finally:

        reset_account_state()

    if remote_ok:

        return True, "Successfully signed out."

    return False, (
        "You have been signed out of this app, "
        "but the server could not confirm sign-out."
    )


def go_to_grammar():

    for path in GRAMMAR_PAGES:

        if (APP_DIR / path).is_file():

            try:

                st.switch_page(path)

                return

            except StreamlitAPIException:

                continue

    st.error(
        "Grammar page unavailable. "
        "Please check its filename in the pages folder."
    )


if "user" not in st.session_state:

    st.session_state["user"] = None


if (
    st.session_state.get("user")
    and st.session_state.get("supabase_client") is None
):

    reset_account_state()

    st.session_state["account_notice"] = (
        False,
        "Your session is unavailable. Please sign in again."
    )


with st.sidebar:

    st.header("👤 Student Account")

    notice = st.session_state.pop(
        "account_notice",
        None
    )

    if notice:

        ok, message = notice

        if ok:

            st.success(message)

        else:

            st.warning(message)

    supabase_configured = (
        get_supabase_client() is not None
    )

    user = st.session_state.get("user")

    if user:

        st.success(
            f"Signed in as:\n\n**{user['email'] or 'Student'}**"
        )

        if st.button(
            "Sign Out",
            use_container_width=True,
        ):

            st.session_state["account_notice"] = sign_out()

            st.rerun()

    else:

        if not supabase_configured:

            st.info(
                "💡 Guest mode is active. "
                "Connect Supabase in Streamlit Secrets "
                "to enable student accounts."
            )

        auth_tab1, auth_tab2 = st.tabs(
            [
                "Sign In",
                "Sign Up"
            ]
        )

        with auth_tab1:

            with st.form(
                "login_form",
                clear_on_submit=True
            ):

                email = st.text_input(
                    "Email",
                    placeholder="student@example.com",
                    key="login_email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    key="login_password"
                )

                submitted = st.form_submit_button(
                    "Sign In",
                    use_container_width=True,
                    disabled=not supabase_configured
                )

                if submitted:

                    ok, msg = sign_in(
                        email,
                        password
                    )

                    if ok:

                        st.session_state["account_notice"] = (
                            ok,
                            msg
                        )

                        st.rerun()

                    else:

                        st.error(msg)

        with auth_tab2:

            with st.form(
                "signup_form",
                clear_on_submit=True
            ):

                new_email = st.text_input(
                    "Email",
                    key="signup_email",
                    placeholder="student@example.com"
                )

                new_password = st.text_input(
                    "Password (6+ characters)",
                    type="password",
                    key="signup_password"
                )

                submitted = st.form_submit_button(
                    "Sign Up",
                    use_container_width=True,
                    disabled=not supabase_configured
                )

                if submitted:

                    ok, msg = sign_up(
                        new_email,
                        new_password
                    )

                    if ok and st.session_state.get("user"):

                        st.session_state["account_notice"] = (
                            ok,
                            msg
                        )

                        st.rerun()

                    elif ok:

                        st.success(msg)

                    else:

                        st.error(msg)


st.title(
    "🎂 Lesson 5. Happy Birthday Around the World"
)


st.markdown(
    """
    Welcome to the Lesson 5 interactive digital textbook.

    Select **Grammar** in the sidebar or click the button below to begin.
    Continue with Reading, Final Challenge, and My Results using the sidebar.
    """
)


st.divider()


st.subheader("📚 Lesson Overview")


col1, col2 = st.columns(2)


with col1:

    st.info(
        "**Listen & Speak**\n"
        "- Asking and answering about birthdays "
        "(`When is your birthday?`)\n"
        "- Asking and explaining reasons "
        "(`Why do you ~? / Because ~`)"
    )


with col2:

    st.success(
        "**Grammar Focus**\n"
        "- Step 1: Observe Examples & Discover Patterns\n"
        "- Step 2: Short Grammar Explanation Video\n"
        "- Step 3: Write Your Own Rules & Examples\n"
        "- Step 4: Quick Check Mini Quiz"
    )


st.divider()


if st.button(
    "👉 Go to Grammar Page",
    type="primary",
    use_container_width=True,
):

    go_to_grammar()
