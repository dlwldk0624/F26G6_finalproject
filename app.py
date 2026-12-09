import base64
import json
import logging
import hashlib
import re
import time
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.parse import urlsplit

import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="Lesson 5: Happy Birthday Around the World",
    page_icon="🎂",
    layout="wide",
)

logger = logging.getLogger(__name__)
APP_TOUR_VIDEO_URL = "https://youtu.be/AAxFaIlCaRY"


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


def auth_config():
    url = str(st.secrets["SUPABASE_URL"]).strip()
    key = str(st.secrets["SUPABASE_KEY"]).strip()
    if not url or not key or is_privileged_key(key):
        raise ValueError("Invalid student authentication configuration")
    return url, key


def new_student_client():
    url, key = auth_config()
    return create_client(url, key)


def get_supabase_client():
    client = st.session_state.get("supabase_client")
    if client is not None:
        return client
    try:
        client = new_student_client()
        st.session_state["supabase_client"] = client
        return client
    except Exception as exc:
        logger.warning("Supabase setup failed (%s)", type(exc).__name__)
        return None


def lookup_config():
    url, _ = auth_config()
    key = str(st.secrets["SUPABASE_LOOKUP_KEY"]).strip()
    if not is_privileged_key(key):
        raise ValueError("Missing server-only lookup credential")
    return url, key


def accounts_available():
    try:
        lookup_config()
        return get_supabase_client() is not None
    except Exception:
        return False


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def log_auth_error(stage, exc):
    code = getattr(exc, "code", None)
    if not isinstance(code, (str, int)) or not re.fullmatch(r"[A-Za-z0-9_]{1,64}", str(code)):
        code = "unknown"
    status = getattr(exc, "status", None)
    if not isinstance(status, int):
        status = getattr(exc, "status_code", None)
    if not isinstance(status, int):
        status = "unknown"
    logger.warning("Auth stage=%s type=%s code=%s status=%s", stage, type(exc).__name__, code, status)


def login_email(username):
    url, key = lookup_config()
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password or parts.query or parts.fragment or parts.path not in ("", "/"):
        raise ValueError("Use the HTTPS project base URL")

    headers = {
        "apikey": key,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if not key.startswith("sb_secret_"):
        headers["Authorization"] = "Bearer " + key

    request = Request(
        url.rstrip("/") + "/rest/v1/rpc/lookup_student_login_email",
        data=json.dumps({"requested_username": username}).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with build_opener(NoRedirect()).open(request, timeout=15) as response:
        result = json.load(response)
    if result is None:
        return None
    if not isinstance(result, str) or not valid_email(result):
        raise RuntimeError("Unexpected login lookup response")
    return result


def own_username(client, uid):
    rows = (client.table("student_usernames").select("username")
            .eq("user_id", str(uid)).limit(1).execute().data)
    return rows[0]["username"] if rows else None


def valid_username(value):
    return re.fullmatch(r"[a-z0-9_]{3,24}", value) is not None


def valid_email(value):
    return len(value) <= 254 and re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value) is not None


def cooldown(key, seconds):
    now = time.monotonic()
    previous = st.session_state.get(key, float("-inf"))
    if now - previous < seconds:
        return False
    st.session_state[key] = now
    return True


def discard_client(client):
    if client is not None:
        try:
            if client.auth.get_session():
                client.auth.sign_out({"scope": "local"})
        except Exception as exc:
            logger.warning("Session cleanup failed (%s)", type(exc).__name__)


def cancel_recovery():
    record = st.session_state.pop("auth_recovery", None)
    if record:
        discard_client(record.get("client"))


def reset_account_state(client=None, user=None):
    cancel_recovery()
    st.session_state.clear()
    st.session_state["user"] = user
    if client is not None:
        st.session_state["supabase_client"] = client


def activate_account(client, response, username):
    if not response.user or not response.session or not username:
        raise RuntimeError("Verified student account required")
    reset_account_state(client=client, user={
        "id": str(response.user.id), "email": response.user.email,
        "username": username,
    })


def sign_in(username, password):
    username = username.strip().lower()
    if not valid_username(username) or not password:
        return False, "Enter your Student ID and password."
    if not cooldown("auth_login_time", 2):
        return False, "Please wait a moment and try again."
    client = None
    stage = "username_lookup"
    try:
        email = login_email(username)
        stage = "password_authentication"
        client = new_student_client()
        if not email:
            email = "unknown-" + hashlib.sha256(username.encode()).hexdigest()[:24] + "@example.invalid"
        response = client.auth.sign_in_with_password({"email": email, "password": password})
        if not response.user or not response.session:
            raise RuntimeError("No session")
        stage = "username_confirmation"
        actual = own_username(client, response.user.id)
        if actual != username:
            raise RuntimeError("Username mismatch")
        stage = "activate_session"
        activate_account(client, response, actual)
        return True, "Successfully signed in!"
    except Exception as exc:
        discard_client(client)
        log_auth_error(stage, exc)
        if stage == "username_lookup":
            return False, "Student account lookup is temporarily unavailable. Please contact your teacher. (AUTH-LOOKUP)"
        if stage in ("username_confirmation", "activate_session"):
            return False, "Could not complete sign-in. Please contact your teacher. (AUTH-SESSION)"
        return False, "Sign in failed. Check your ID, new password, and email verification. (AUTH-CREDENTIALS)"


def sign_up(username, email, password, confirmation):
    username = username.strip().lower()
    email = email.strip().lower()
    if not valid_username(username):
        return False, "Use 3–24 letters, numbers, or underscores for your ID."
    if not valid_email(email):
        return False, "Enter a valid recovery email."
    if len(password) < 8 or password != confirmation:
        return False, "Use at least 8 characters and enter matching passwords."
    if not cooldown("auth_email_time", 60):
        return False, "Wait 60 seconds before requesting another email."
    client = None
    try:
        client = new_student_client()
        response = client.auth.sign_up({
            "email": email, "password": password,
            "options": {"data": {"student_username": username}},
        })
        if response.session:
            discard_client(client)
            return False, "Email confirmation must be enabled by the teacher before registration."
        if not response.user:
            raise RuntimeError("Signup not completed")
        st.session_state["auth_pending_signup"] = {"email": email, "username": username}
        return True, "If registration is available, check your email for the verification code below."
    except Exception as exc:
        discard_client(client)
        logger.warning("Sign up failed (%s)", type(exc).__name__)
        return False, "Registration could not be completed. Try a different ID or contact your teacher."


def verify_signup(token):
    pending = st.session_state.get("auth_pending_signup")
    if not pending or not token.strip().isdigit():
        return False, "Enter the verification code from your email."
    if not cooldown("auth_verify_time", 2):
        return False, "Please wait a moment."
    client = None
    try:
        client = new_student_client()
        response = client.auth.verify_otp({"email": pending["email"], "token": token.strip(), "type": "email"})
        if not response.user or not response.session:
            raise RuntimeError("No verified session")
        username = own_username(client, response.user.id)
        if username != pending["username"]:
            raise RuntimeError("Signup username mismatch")
        activate_account(client, response, username)
        return True, "Email verified. You are now signed in!"
    except Exception as exc:
        discard_client(client)
        logger.warning("Signup verification failed (%s)", type(exc).__name__)
        return False, "Verification failed. Check the code or use Find Account if you already have an account."


def send_recovery(email):
    email = email.strip().lower()
    if not valid_email(email):
        return False, "Enter your registered recovery email."
    if not cooldown("auth_email_time", 60):
        return False, "Wait 60 seconds before requesting another email."
    cancel_recovery()
    try:
        new_student_client().auth.reset_password_for_email(email)
    except Exception as exc:
        logger.warning("Recovery request failed (%s)", type(exc).__name__)
    st.session_state["auth_recovery"] = {"email": email, "verified": False}
    return True, "If an account exists, a verification code will be sent to that email."


def verify_recovery(token):
    record = st.session_state.get("auth_recovery")
    if not record or not token.strip().isdigit():
        return False, "Enter the verification code from your email."
    if not cooldown("auth_verify_time", 2):
        return False, "Please wait a moment."
    client = None
    try:
        client = new_student_client()
        response = client.auth.verify_otp({"email": record["email"], "token": token.strip(), "type": "recovery"})
        if not response.user or not response.session:
            raise RuntimeError("No verified recovery session")
        uid = str(response.user.id)
        username = own_username(client, uid)
        record.update(verified=True, client=client, uid=uid, username=username, expires=time.monotonic()+600)
        return True, "Identity verified."
    except Exception as exc:
        discard_client(client)
        logger.warning("Recovery verification failed (%s)", type(exc).__name__)
        return False, "Invalid or expired code. Request a new code if needed."


def verified_recovery():
    record = st.session_state.get("auth_recovery")
    if not record or not record.get("verified"):
        raise RuntimeError("Verify your email first")
    if time.monotonic() >= record["expires"]:
        cancel_recovery()
        raise RuntimeError("Recovery expired")
    session = record["client"].auth.get_session()
    if not session or str(session.user.id) != record["uid"]:
        cancel_recovery()
        raise RuntimeError("Invalid recovery session")
    return record


def claim_username(username):
    username = username.strip().lower()
    if not valid_username(username):
        return False, "Use 3–24 letters, numbers, or underscores."
    try:
        record = verified_recovery()
        result = record["client"].rpc("claim_student_username", {"requested_username": username}).execute().data
        if not isinstance(result, str) or not valid_username(result):
            raise RuntimeError("ID unavailable")
        record["username"] = result
        return True, "Your Student ID has been set."
    except Exception as exc:
        logger.warning("ID setup failed (%s)", type(exc).__name__)
        return False, "Could not set this ID. Try another ID or verify your email again."


def reset_password(password, confirmation):
    if len(password) < 8 or password != confirmation:
        return False, "Use at least 8 characters and enter matching passwords."
    try:
        record = verified_recovery()
        client = record["client"]
        email = record["email"]
        uid = record["uid"]
        username = record.get("username")
        response = client.auth.update_user({"password": password})
        if not response.user or str(response.user.id) != uid:
            raise RuntimeError("Password update not confirmed")
    except Exception as exc:
        log_auth_error("password_update", exc)
        return False, "Password could not be changed. Check the password rules or verify your email again. (AUTH-RESET)"

    try:
        client.auth.sign_out({"scope": "global"})
    except Exception as exc:
        log_auth_error("revoke_previous_sessions", exc)
    cancel_recovery()
    st.session_state.pop("supabase_client", None)

    verification_client = None
    stage = "verify_new_password"
    try:
        verification_client = new_student_client()
        verification = verification_client.auth.sign_in_with_password({"email": email, "password": password})
        if not verification.user or not verification.session or str(verification.user.id) != uid:
            raise RuntimeError("New password session could not be confirmed")
        stage = "verify_username_lookup_after_reset"
        if not username or own_username(verification_client, uid) != username:
            raise RuntimeError("Student ID could not be confirmed")
        mapped_email = login_email(username)
        if not mapped_email or mapped_email.lower() != email.lower():
            raise RuntimeError("Student ID mapping could not be confirmed")
    except Exception as exc:
        log_auth_error(stage, exc)
        if stage == "verify_new_password":
            return False, "The password update was accepted, but a fresh sign-in could not be verified. Try signing in with your new password. If it fails, contact your teacher. (AUTH-RESET-VERIFY)"
        return False, "Your new password was verified, but Student ID lookup failed. Please contact your teacher. (AUTH-LOOKUP)"
    finally:
        discard_client(verification_client)

    return True, "Password updated and verified. Sign in with your Student ID and new password."


def sign_out():
    client = st.session_state.get("supabase_client")
    try:
        if client is not None:
            client.auth.sign_out({"scope": "local"})
        return True, "Successfully signed out."
    except Exception as exc:
        logger.warning("Sign out failed (%s)", type(exc).__name__)
        return False, "Signed out of this app, but server sign-out could not be confirmed."
    finally:
        reset_account_state()


def notify_and_rerun(ok, message):
    st.session_state["account_notice"] = (ok, message)
    st.rerun()


def render_instructions():
    st.title("🎂 Lesson 5. Happy Birthday Around the World")
    st.caption("✈️ Birthday English Trip · Interactive Digital Textbook")
    st.markdown(
        """
        Welcome to **Birthday English Trip!**

        Explore how people celebrate birthdays in different countries while
        learning English. This interactive textbook helps you discover grammar
        patterns, understand a reading passage, and check what you have learned.
        Work at your own pace and follow the learning journey below.
        """
    )

    st.divider()
    st.subheader("🎬 App Tour: How to Use This App")
    st.write(
        "Watch this short video to learn how to move between pages, "
        "use the learning activities, and check your results."
    )

    with st.container(border=True):
        if APP_TOUR_VIDEO_URL.strip():
            st.video(APP_TOUR_VIDEO_URL.strip())
            st.link_button("Watch on YouTube", APP_TOUR_VIDEO_URL.strip())
        else:
            st.info(
                "🎥 App Tour Video — Coming Soon. "
                "Watch this space for the app tutorial. "
                "For now, follow the written instructions below."
            )

    st.divider()
    st.subheader("📚 Lesson Overview")
    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "**🧩 Learning Focus 1: Grammar**\n\n"
            "Learn to ask and answer questions about dates and reasons.\n\n"
            "- Ask about time and dates using When.\n"
            "- Ask and explain reasons using Why and Because.\n"
            "- Use on and ordinal numbers to talk about dates."
        )

    with col2:
        st.success(
            "**📖 Learning Focus 2: Reading**\n\n"
            "Read a story about birthday traditions around the world.\n\n"
            "- Identify the main idea through skimming.\n"
            "- Find specific information through scanning.\n"
            "- Understand the story and connect it to grammar."
        )

    st.divider()
    st.subheader("🗺️ Your Learning Journey")
    st.caption("Instructions → Grammar → Reading → Final Challenge → My Results")

    with st.container(border=True):
        st.markdown("**1. 🧩 Grammar — Discover the patterns**")
        st.markdown(
            "Observe examples, watch a short grammar video, write your own "
            "rules and examples, and complete the five-question mini quiz."
        )

    with st.container(border=True):
        st.markdown("**2. 📖 Reading — Explore birthday traditions**")
        st.markdown(
            "Make a prediction, read or listen to the story, practice skimming "
            "and scanning, check your understanding, and find grammar expressions "
            "in the text. Visit five countries using the interactive map or country "
            "buttons to explore their birthday traditions and hear local greetings."
        )
        st.caption(
            "Before Reading → Read / Listen → Skimming → Scanning → "
            "Check → Find the Grammar! → Destinations"
        )

    with st.container(border=True):
        st.markdown("**3. 🏆 Final Challenge — Test yourself**")
        st.markdown(
            "Answer five Grammar questions and five Reading questions. "
            "Submit all ten answers to see your score and review the explanations."
        )

    with st.container(border=True):
        st.markdown("**4. 📊 My Results — Review your progress**")
        st.markdown(
            "Review your Final Challenge scores, answers, explanations, "
            "and attempt history. You can also view your available Reading "
            "Check scores and try the challenge again."
        )

    st.divider()
    st.subheader("💡 Before You Start")
    st.markdown(
        """
        - **Navigate:** Use the menu on the left to move between pages.
        - **Student account:** Sign in with your Student ID before starting your activities if student accounts are enabled. Use your recovery email to find your ID or reset your password.
        - **Guest mode:** You can study without signing in. Guest records and unsaved work may disappear when you sign in, sign out, or close the session.
        - **Save your work:** Grammar and Reading practice can be saved when the database is connected and you are signed in. Final Challenge records are currently session-based.
        - **Focus mode:** Use Full Screen in Grammar or Reading for fewer distractions, and exit it to return to the menu.
        """
    )

    st.divider()
    if st.button(
        "👉 Go to Grammar Page",
        type="primary",
        use_container_width=True,
    ):
        st.switch_page(grammar_page)


instructions_page = st.Page(
    render_instructions,
    title="Instructions",
    icon="📋",
    default=True,
)

grammar_page = st.Page(
    "pages/1_Grammar.py",
    title="Grammar",
    icon="🧩",
)

reading_page = st.Page(
    "pages/2_Reading.py",
    title="Reading",
    icon="📖",
)

challenge_page = st.Page(
    "pages/3_Final_Challenge.py",
    title="Final Challenge",
    icon="🏆",
)

results_page = st.Page(
    "pages/4_My_Results.py",
    title="My Results",
    icon="📊",
)

current_page = st.navigation(
    [instructions_page, grammar_page, reading_page, challenge_page, results_page]
)


if "user" not in st.session_state:
    st.session_state["user"] = None

if st.session_state.get("user") and st.session_state.get("supabase_client") is None:
    reset_account_state()
    st.session_state["account_notice"] = (False, "Please sign in again.")

with st.sidebar:
    st.header("👤 Student Account")
    notice = st.session_state.pop("account_notice", None)
    if notice:
        (st.success if notice[0] else st.warning)(notice[1])

    user = st.session_state.get("user")
    configured = accounts_available()
    recovery = st.session_state.get("auth_recovery")
    if recovery and recovery.get("verified") and time.monotonic() >= recovery["expires"]:
        cancel_recovery()
        st.warning("Recovery expired. Request a new code.")

    if user:
        st.success("Signed in as:")
        st.write(user.get("username") or "Student")
        if st.button("Sign Out", use_container_width=True):
            ok, msg = sign_out()
            notify_and_rerun(ok, msg)
    else:
        if not configured:
            st.info("💡 Guest mode is active. Student accounts are not configured yet.")

        login_tab, signup_tab, recovery_tab = st.tabs(["Sign In", "Sign Up", "Find Account"])
        with login_tab:
            with st.form("login_form", clear_on_submit=True):
                username = st.text_input("Student ID", placeholder="student01")
                password = st.text_input("Password", type="password")
                if st.form_submit_button("Sign In", use_container_width=True, disabled=not configured):
                    ok, msg = sign_in(username, password)
                    if ok:
                        notify_and_rerun(ok, msg)
                    else:
                        st.error(msg)
            st.caption("Forgot your ID or password? Open Find Account.")

        with signup_tab:
            with st.form("signup_form", clear_on_submit=True):
                new_id = st.text_input("Student ID", key="signup_id", placeholder="student01")
                email = st.text_input("Recovery Email", key="signup_email")
                new_password = st.text_input("Password (8+ characters)", type="password", key="signup_password")
                confirmation = st.text_input("Confirm Password", type="password", key="signup_confirm")
                if st.form_submit_button("Create Account", use_container_width=True, disabled=not configured):
                    ok, msg = sign_up(new_id, email, new_password, confirmation)
                    (st.success if ok else st.error)(msg)
            if st.session_state.get("auth_pending_signup"):
                with st.form("signup_verify", clear_on_submit=True):
                    code = st.text_input("Email verification code", type="password")
                    if st.form_submit_button("Verify Email", disabled=not configured):
                        ok, msg = verify_signup(code)
                        if ok:
                            notify_and_rerun(ok, msg)
                        else:
                            st.error(msg)
            st.caption("Use your recovery email if you forget your ID or password.")

        with recovery_tab:
            st.subheader("Find ID / Reset Password")
            record = st.session_state.get("auth_recovery")
            if not record or not record.get("verified"):
                with st.form("recover_send", clear_on_submit=True):
                    email = st.text_input("Registered recovery email", key="recover_email")
                    if st.form_submit_button("Send Verification Code", disabled=not configured):
                        ok, msg = send_recovery(email)
                        (st.success if ok else st.error)(msg)
                if st.session_state.get("auth_recovery"):
                    with st.form("recover_verify", clear_on_submit=True):
                        code = st.text_input("Verification code", type="password", key="recover_code")
                        if st.form_submit_button("Verify Code", disabled=not configured):
                            ok, msg = verify_recovery(code)
                            if ok:
                                notify_and_rerun(ok, msg)
                            else:
                                st.error(msg)
            else:
                if record.get("username"):
                    st.success("Your Student ID:")
                    st.code(record["username"], language=None)
                    with st.form("recover_password", clear_on_submit=True):
                        new = st.text_input("New Password (8+ characters)", type="password")
                        confirm = st.text_input("Confirm New Password", type="password")
                        if st.form_submit_button("Reset Password", disabled=not configured):
                            ok, msg = reset_password(new, confirm)
                            if ok or not st.session_state.get("auth_recovery"):
                                notify_and_rerun(ok, msg)
                            else:
                                st.error(msg)
                else:
                    st.info("This account does not have a Student ID yet. Choose one to keep your existing account and learning records.")
                    with st.form("recover_claim", clear_on_submit=True):
                        new_id = st.text_input("Choose a Student ID")
                        if st.form_submit_button("Set Student ID", disabled=not configured):
                            ok, msg = claim_username(new_id)
                            if ok:
                                notify_and_rerun(ok, msg)
                            else:
                                st.error(msg)
            if st.session_state.get("auth_recovery") and st.button("Close Recovery", key="close_recovery"):
                cancel_recovery()
                st.rerun()

st.session_state["instructions_page"] = instructions_page
current_page.run()
