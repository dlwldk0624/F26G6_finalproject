import streamlit as st
from supabase import create_client


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Lesson 5: Happy Birthday Around the World",
    page_icon="🎂",
    layout="wide",
)


# =========================================================
# SUPABASE CONNECTION
# =========================================================

def get_supabase_client():
    """
    Create one Supabase client for the current Streamlit session.
    If Supabase Secrets are not configured, the app runs in guest mode.
    """

    if "supabase_client" in st.session_state:
        return st.session_state["supabase_client"]

    try:
        supabase_url = st.secrets["SUPABASE_URL"]
        supabase_key = st.secrets["SUPABASE_KEY"]

        client = create_client(
            supabase_url,
            supabase_key,
        )

        st.session_state["supabase_client"] = client

        return client

    except Exception:
        return None


# =========================================================
# AUTHENTICATION FUNCTIONS
# =========================================================

def sign_in(email, password):

    client = get_supabase_client()

    if client is None:
        return False, "Supabase is not connected. Please use guest mode."

    if not email or not password:
        return False, "Please enter your email and password."

    try:

        response = client.auth.sign_in_with_password(
            {
                "email": email,
                "password": password,
            }
        )

        if response.user:

            st.session_state["user"] = {
                "id": response.user.id,
                "email": response.user.email,
            }

            return True, "Successfully signed in!"

        return False, "Sign in failed."

    except Exception as e:

        return False, f"Sign in failed: {e}"


def sign_up(email, password):

    client = get_supabase_client()

    if client is None:
        return False, "Supabase is not connected. Please use guest mode."

    if not email or not password:
        return False, "Please enter your email and password."

    if len(password) < 6:
        return False, "Password must contain at least 6 characters."

    try:

        response = client.auth.sign_up(
            {
                "email": email,
                "password": password,
            }
        )

        if response.user:

            return (
                True,
                "Account created successfully! "
                "Please check your email if email confirmation is enabled."
            )

        return False, "Sign up failed."

    except Exception as e:

        return False, f"Sign up failed: {e}"


def sign_out():

    client = get_supabase_client()

    if client is not None:

        try:
            client.auth.sign_out()

        except Exception:
            pass

    st.session_state.pop("user", None)


# =========================================================
# SESSION STATE
# =========================================================

if "user" not in st.session_state:
    st.session_state["user"] = None


# =========================================================
# SIDEBAR AUTHENTICATION
# =========================================================

with st.sidebar:

    st.header("👤 Student Account")

    supabase_connected = get_supabase_client() is not None

    user = st.session_state.get("user")

    # -----------------------------------------------------
    # SIGNED IN
    # -----------------------------------------------------

    if user:

        st.success(
            f"Signed in as:\n\n**{user['email']}**"
        )

        if st.button(
            "Sign Out",
            use_container_width=True,
        ):

            sign_out()
            st.rerun()

    # -----------------------------------------------------
    # GUEST / SIGN IN / SIGN UP
    # -----------------------------------------------------

    else:

        if not supabase_connected:

            st.info(
                "💡 Guest mode is active. "
                "Connect Supabase in Streamlit Secrets "
                "to enable student accounts."
            )

        auth_tab1, auth_tab2 = st.tabs(
            [
                "Sign In",
                "Sign Up",
            ]
        )

        # -------------------------
        # SIGN IN
        # -------------------------

        with auth_tab1:

            with st.form("login_form"):

                email = st.text_input(
                    "Email",
                    placeholder="student@example.com",
                )

                password = st.text_input(
                    "Password",
                    type="password",
                )

                submitted = st.form_submit_button(
                    "Sign In",
                    use_container_width=True,
                )

                if submitted:

                    ok, msg = sign_in(
                        email,
                        password,
                    )

                    if ok:

                        st.success(msg)
                        st.rerun()

                    else:

                        st.error(msg)

        # -------------------------
        # SIGN UP
        # -------------------------

        with auth_tab2:

            with st.form("signup_form"):

                new_email = st.text_input(
                    "Email",
                    key="signup_email",
                    placeholder="student@example.com",
                )

                new_password = st.text_input(
                    "Password (6+ characters)",
                    type="password",
                    key="signup_password",
                )

                submitted = st.form_submit_button(
                    "Sign Up",
                    use_container_width=True,
                )

                if submitted:

                    ok, msg = sign_up(
                        new_email,
                        new_password,
                    )

                    if ok:

                        st.success(msg)

                    else:

                        st.error(msg)


# =========================================================
# HOME PAGE
# =========================================================

st.title(
    "🎂 Lesson 5. Happy Birthday Around the World"
)

st.markdown(
    """
    Welcome to the Lesson 5 interactive digital textbook.

    Select **Grammar** in the sidebar or click the button below to begin.
    """
)

st.divider()


# =========================================================
# LESSON OVERVIEW
# =========================================================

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


# =========================================================
# START BUTTON
# =========================================================

if st.button(
    "👉 Go to Grammar Page",
    type="primary",
    use_container_width=True,
):

    st.switch_page(
        "pages/1_Grammar.py"
    )
