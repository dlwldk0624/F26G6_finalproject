import json
import logging
from datetime import datetime, timezone
from io import BytesIO
from uuid import uuid4

import streamlit as st
import streamlit.components.v1 as components
from gtts import gTTS

st.set_page_config(
    page_title="Birthday English Trip | Reading",
    page_icon="✈️",
    layout="wide",
)

LESSON_ID = "Lesson 5"
READING_SCORES_TABLE = "reading_scores"
logger = logging.getLogger(__name__)

STAGES = [
    "Before Reading",
    "Read / Listen",
    "Skimming",
    "Scanning",
    "Check",
    "Find the Grammar!",
    "Destinations",
]

PASSAGE = [
    "It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.",
    "At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”",
    "The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”",
    "At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.",
    "In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”",
    "Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”",
]

SKIM = [
    (
        "What is the main idea of the passage?",
        [
            "Hajun learns about birthday traditions from different countries.",
            "Hajun learns how to cook at camp.",
            "Hajun plans a trip to Germany.",
        ],
        0,
        "The whole story is about Hajun’s birthday and traditions from five countries.",
    ),
    (
        "Which is the best title for the passage?",
        [
            "A Bowl of Noodles",
            "Hajun’s Birthday Around the World",
            "The Last Dinner at Camp",
        ],
        1,
        "This title covers the whole celebration, not just one event.",
    ),
]

SCAN = [
    (
        "When is Hajun’s birthday?",
        ["July 14th", "July 15th", "July 16th"],
        1,
        "Paragraph 1: Tomorrow is July 15th.",
    ),
    (
        "How old is Hajun on his birthday?",
        ["Twelve", "Thirteen", "Fourteen"],
        1,
        "Paragraph 2: You’re thirteen tomorrow!",
    ),
    (
        "Who suggests having a party for Hajun?",
        ["Diego", "Lucas", "Mei"],
        0,
        "Paragraph 1: Diego suggests having a party.",
    ),
    (
        "What does the camp cook give Hajun?",
        ["A cake", "Long noodles", "Seaweed soup"],
        2,
        "Paragraph 3: The cook gives him seaweed soup.",
    ),
    (
        "Which country is connected with the piñata?",
        ["Brazil", "Mexico", "China"],
        1,
        "Paragraph 5: Mexico is connected with the piñata.",
    ),
    (
        "How many candles are on the cake?",
        ["Five", "Fifteen", "Thirteen"],
        2,
        "Paragraph 6: The cake has thirteen candles.",
    ),
]

CHECK = [
    {
        "id": "c1",
        "question": "Why does Lena stop Mei at dinner?",
        "options": [
            "She wants to eat the cake first.",
            "An early birthday greeting brings bad luck in Germany.",
            "She does not know Hajun’s age.",
        ],
        "answer": "An early birthday greeting brings bad luck in Germany.",
        "feedback": "Lena explains that an early birthday greeting brings bad luck in Germany.",
    },
    {
        "id": "c2",
        "question": "True or False: Long noodles mean a long life, so Hajun should not cut them.",
        "options": ["True", "False"],
        "answer": "True",
        "feedback": "Mei explains that long noodles mean a long life.",
    },
    {
        "id": "c3",
        "question": "Match each country with its birthday tradition.",
        "type": "match",
        "countries": ["Korea", "Mexico", "Brazil"],
        "traditions": [
            "Eating seaweed soup",
            "Hitting a piñata",
            "Pulling the birthday person’s ear",
        ],
        "answer": {
            "Korea": "Eating seaweed soup",
            "Mexico": "Hitting a piñata",
            "Brazil": "Pulling the birthday person’s ear",
        },
        "feedback": "Korea: seaweed soup; Mexico: piñata; Brazil: ear pulling.",
    },
    {
        "id": "c4",
        "question": "Which sequence shows what happened on Hajun’s birthday?",
        "options": [
            "Long noodles → seaweed soup → piñata",
            "Seaweed soup → long noodles → piñata",
            "Piñata → long noodles → seaweed soup",
        ],
        "answer": "Seaweed soup → long noodles → piñata",
        "feedback": "Soup in the morning, noodles at lunch, and a piñata in the evening.",
    },
    {
        "id": "c5",
        "question": "What makes this birthday special for Hajun?",
        "options": [
            "He celebrates traditions from five countries.",
            "He leaves camp to visit five countries.",
            "He learns to make a piñata by himself.",
        ],
        "answer": "He celebrates traditions from five countries.",
        "feedback": "Hajun says he has birthday traditions from five countries.",
    },
]

GRAMMAR = [
    (
        "Find the date containing an ordinal number.",
        "July 15th",
        "15th is an ordinal number.",
    ),
    (
        "Find Mei’s Why question when Lena stops her.",
        "Why not?",
        "Mei asks why she should not greet Hajun early.",
    ),
    (
        "Find Lena’s Because expression.",
        "Because in Germany, an early ‘happy birthday’ brings bad luck",
        "Because introduces Lena’s reason.",
    ),
    (
        "Find Lucas’s short Why question about seaweed soup.",
        "Why?",
        "Lucas asks for a reason.",
    ),
    (
        "Find the Because sentence that answers Lucas.",
        "Because mothers eat it after they have a baby.",
        "Because introduces Hajun’s reason.",
    ),
    (
        "Find Hajun’s Why question about noodles.",
        "Why are they so long?",
        "Why asks about the length of the noodles.",
    ),
]

COUNTRIES = [
    {
        "code": "de",
        "country": "Germany",
        "flag": "🇩🇪",
        "lat": 51.16,
        "lon": 10.45,
        "tradition": "An early birthday greeting brings bad luck.",
        "evidence": "“Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says.",
        "greeting": "Alles Gute zum Geburtstag!",
        "language": "German",
        "tts": "de",
    },
    {
        "code": "kr",
        "country": "Korea",
        "flag": "🇰🇷",
        "lat": 36.50,
        "lon": 127.90,
        "tradition": "People eat seaweed soup on birthdays. It reminds them of their moms.",
        "evidence": "“In Korea, we eat seaweed soup on our birthday,” Hajun says.",
        "greeting": "생일 축하해요!",
        "language": "Korean",
        "tts": "ko",
    },
    {
        "code": "cn",
        "country": "China",
        "flag": "🇨🇳",
        "lat": 35.86,
        "lon": 104.20,
        "tradition": "Long noodles mean a long life. People eat them on birthdays.",
        "evidence": "“In China, we eat long noodles on birthdays.”",
        "greeting": "生日快乐！",
        "language": "Mandarin Chinese",
        "tts": "zh-CN",
    },
    {
        "code": "mx",
        "country": "Mexico",
        "flag": "🇲🇽",
        "lat": 23.63,
        "lon": -102.55,
        "tradition": "People hit a piñata at birthday parties.",
        "evidence": "“In Mexico, we hit a piñata at birthday parties.”",
        "greeting": "¡Feliz cumpleaños!",
        "language": "Spanish",
        "tts": "es",
    },
    {
        "code": "br",
        "country": "Brazil",
        "flag": "🇧🇷",
        "lat": -14.23,
        "lon": -51.93,
        "tradition": "People pull the birthday person’s ear once for each year.",
        "evidence": "“In Brazil, we pull the birthday person’s ear, once for each year!”",
        "greeting": "Feliz aniversário!",
        "language": "Brazilian Portuguese",
        "tts": "pt",
    },
]

GUIDES = [
    "What do you already know about birthdays?",
    "Listen while you read.",
    "Look for the big idea.",
    "Search for specific details.",
    "Use the passage to support your answers.",
    "Use what you learned in Learning Focus 1.",
    "Visit all five countries!",
]


def get_user_id():
    user = st.session_state.get("user")
    uid = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    return str(uid) if uid else None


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


def load_reading_scores(user_id):
    try:
        client = get_supabase_client(user_id)
        rows = (
            client.table(READING_SCORES_TABLE)
            .select(
                "attempt_id,user_id,lesson_id,activity_id,"
                "score,total,percentage,answers,completed_at"
            )
            .eq("user_id", user_id)
            .eq("lesson_id", LESSON_ID)
            .eq("activity_id", "reading-check")
            .order("completed_at", desc=True)
            .limit(10)
            .execute()
            .data
        )
        return rows or []
    except Exception as exc:
        log_failure("Reading history load", exc)
        return []


def save_reading_score(result):
    try:
        client = get_supabase_client(result["user_id"])

        fields = (
            "attempt_id",
            "user_id",
            "lesson_id",
            "activity_id",
            "score",
            "total",
            "percentage",
            "answers",
            "completed_at",
        )
        payload = {field: result[field] for field in fields}

        client.table(READING_SCORES_TABLE).upsert(
            payload,
            on_conflict="attempt_id",
            ignore_duplicates=True,
        ).execute()

        rows = (
            client.table(READING_SCORES_TABLE)
            .select("score,total,percentage,answers")
            .eq("user_id", result["user_id"])
            .eq("lesson_id", LESSON_ID)
            .eq("attempt_id", result["attempt_id"])
            .limit(1)
            .execute()
            .data
        )

        if not rows:
            raise RuntimeError("Saved Reading result could not be confirmed.")

        saved = rows[0]
        if (
            saved.get("score") != result["score"]
            or saved.get("total") != result["total"]
            or saved.get("percentage") != result["percentage"]
            or saved.get("answers") != result["answers"]
        ):
            raise RuntimeError("Saved Reading result does not match the submitted result.")

        return True, "Your Reading Check score was saved to Supabase!"

    except Exception as exc:
        log_failure("Reading score save", exc)
        return (
            False,
            "Your result is still available in this session, but it could not be "
            "saved to Supabase. Check your sign-in or database connection.",
        )


@st.cache_data(show_spinner=False, max_entries=64)
def make_audio(text, lang="en", tld="com"):
    buffer = BytesIO()
    gTTS(text=text, lang=lang, tld=tld, timeout=15).write_to_fp(buffer)
    return buffer.getvalue()


def play_audio(text, lang="en", tld="com"):
    try:
        with st.spinner("Preparing audio..."):
            data = make_audio(text, lang, tld)
        st.audio(data, format="audio/mp3")
    except Exception as exc:
        log_failure("Audio generation", exc)
        st.warning("Audio is unavailable. Please try again or check your connection.")


def reset_reading_state(owner):
    st.session_state.reading_state = {
        "owner": owner,
        "epoch": uuid4().hex,
        "stage": 0,
        "prediction": None,
        "fulltext": False,
        "fullscreen": False,
        "skim": {},
        "scan": {},
        "check": {},
        "check_match": {},
        "check_submitted": False,
        "check_result": None,
        "check_saved": False,
        "grammar": {},
        "country": None,
        "visited": [],
        "attempt_id": str(uuid4()),
    }


def ensure_state():
    user_id = get_user_id()
    owner = user_id or "guest"

    if (
        "reading_state" not in st.session_state
        or st.session_state.reading_state.get("owner") != owner
    ):
        reset_reading_state(owner)

    return user_id, owner, st.session_state.reading_state


def store_local_reading_result(owner, result):
    store = st.session_state.setdefault("reading_check_results", {})
    history = store.setdefault(owner, [])

    if not any(
        isinstance(row, dict)
        and row.get("attempt_id") == result["attempt_id"]
        for row in history
    ):
        history.append(result)


def quiz_card(question, choices, correct_index, feedback, key):
    answer = st.radio(
        question,
        choices,
        index=None,
        key=key,
    )

    if answer is not None:
        if answer == choices[correct_index]:
            st.success(f"✅ Correct! {feedback}")
        else:
            st.error(f"❌ Try again. {feedback}")


def render_header(state):
    left, right = st.columns([4, 1.2])

    with left:
        st.caption("✈️ Birthday English Trip · Lesson 5")
        st.title("📖 Reading Time")
        st.caption(
            "Learning Objective: Students will be able to identify the main idea "
            "and specific information in a text about birthday traditions around the world."
        )

    with right:
        st.write("")
        label = "🗗 Exit Full Screen" if state["fullscreen"] else "🖥️ Full Screen"
        if st.button(label, use_container_width=True):
            state["fullscreen"] = not state["fullscreen"]
            st.rerun()

    if state["fullscreen"]:
        st.markdown(
            """
            <style>
            [data-testid="stSidebar"] {display:none !important;}
            [data-testid="stSidebarCollapsedControl"] {display:none !important;}
            header[data-testid="stHeader"] {visibility:hidden;height:0;}
            .block-container {max-width:1200px;padding-top:1rem;}
            </style>
            """,
            unsafe_allow_html=True,
        )


def render_navigation(state):
    stage = state["stage"]

    st.progress(
        (stage + 1) / len(STAGES),
        text=f"Stage {stage + 1} of {len(STAGES)} · {STAGES[stage]}",
    )
    st.info(f"💡 {GUIDES[stage]}")

    cols = st.columns(len(STAGES))
    for idx, name in enumerate(STAGES):
        with cols[idx]:
            if st.button(
                f"{idx + 1}. {name}",
                key=f"reading_nav_{idx}",
                type="primary" if idx == stage else "secondary",
                use_container_width=True,
            ):
                state["stage"] = idx
                st.rerun()


def render_before_reading(state):
    st.subheader("1️⃣ Before Reading")
    st.write(
        "People celebrate birthdays in many different ways. "
        "What do you think people might do on birthdays in different countries?"
    )

    choice = st.radio(
        "Choose one prediction.",
        [
            "People may eat special foods.",
            "People may have special party traditions.",
            "Birthday traditions may be different from country to country.",
        ],
        index=None,
        key="reading_prediction",
    )

    if choice:
        state["prediction"] = choice
        st.success("Prediction saved! Read the passage and see what you discover.")


def render_passage_card(state):
    full_label = "Hide Full Text" if state["fulltext"] else "Full Text"

    if st.button(f"📄 {full_label}", key="reading_full_text"):
        state["fulltext"] = not state["fulltext"]
        st.rerun()

    if state["fulltext"]:
        with st.container(border=True):
            st.markdown("### Happy Birthday Around the World")
            for paragraph in PASSAGE:
                st.markdown(paragraph)


def render_read_listen(state):
    st.subheader("2️⃣ Read / Listen")
    st.write("Read the exact passage. You can listen to each paragraph separately.")
    render_passage_card(state)

    for idx, paragraph in enumerate(PASSAGE, start=1):
        with st.container(border=True):
            st.markdown(f"**Paragraph {idx}**")
            st.markdown(paragraph)
            if st.button(
                f"🔊 Play Paragraph {idx}",
                key=f"reading_audio_{idx}",
            ):
                play_audio(paragraph)


def render_skimming(state):
    st.subheader("3️⃣ Skimming")
    st.write(
        "Skimming means reading quickly to understand the overall idea. "
        "Do not focus on every small detail."
    )

    for idx, (question, choices, answer, feedback) in enumerate(SKIM):
        quiz_card(
            question,
            choices,
            answer,
            feedback,
            f"reading_skim_{idx}",
        )


def render_scanning(state):
    st.subheader("4️⃣ Scanning")
    st.write(
        "Scanning means looking for specific information such as names, dates, "
        "countries, foods, or actions."
    )

    for idx, (question, choices, answer, feedback) in enumerate(SCAN):
        quiz_card(
            question,
            choices,
            answer,
            feedback,
            f"reading_scan_{idx}",
        )


def collect_check_answers(state):
    answers = []

    for item in CHECK:
        if item.get("type") == "match":
            selected = {
                country: state["check_match"].get(country)
                for country in item["countries"]
            }
            answers.append(
                {
                    "question_id": item["id"],
                    "answer": selected,
                }
            )
        else:
            answers.append(
                {
                    "question_id": item["id"],
                    "answer": state["check"].get(item["id"]),
                }
            )

    return answers


def check_complete(state):
    for item in CHECK:
        if item.get("type") == "match":
            if any(
                not state["check_match"].get(country)
                for country in item["countries"]
            ):
                return False
        elif not state["check"].get(item["id"]):
            return False

    return True


def score_check(state):
    score = 0

    for item in CHECK:
        if item.get("type") == "match":
            selected = {
                country: state["check_match"].get(country)
                for country in item["countries"]
            }
            if selected == item["answer"]:
                score += 1
        elif state["check"].get(item["id"]) == item["answer"]:
            score += 1

    return score


def render_check(user_id, owner, state):
    st.subheader("5️⃣ Check")
    st.write("Answer all five questions, then submit your Reading Check.")

    if state["check_submitted"] and state["check_result"]:
        result = state["check_result"]
        score = result["score"]

        st.metric(
            "Reading Check",
            f"{score} / 5",
            delta=f"{result['percentage']}%",
        )

        if score == 5:
            st.success("🎉 Excellent! You understood the passage very well.")
        elif score >= 3:
            st.info("👍 Good job! Review the feedback for any questions you missed.")
        else:
            st.warning("💪 Read the passage again and try one more time.")

        for item in CHECK:
            with st.container(border=True):
                st.markdown(f"**{item['question']}**")

                if item.get("type") == "match":
                    selected = {
                        country: state["check_match"].get(country)
                        for country in item["countries"]
                    }
                    correct = selected == item["answer"]
                    st.write("Your answer:", selected)
                else:
                    selected = state["check"].get(item["id"])
                    correct = selected == item["answer"]
                    st.write("Your answer:", selected)

                if correct:
                    st.success(f"✅ Correct. {item['feedback']}")
                else:
                    st.error(f"❌ Incorrect. {item['feedback']}")

        if user_id:
            if state["check_saved"]:
                st.success("Your Reading Check result was saved to Supabase.")
            else:
                st.warning(
                    "Your result is available in this session, but it was not saved to Supabase."
                )
        else:
            st.caption(
                "Guest mode: this result is stored in this Streamlit session only."
            )

        if st.button("🔄 Retry Reading Check", key="reading_retry_check"):
            state["check"] = {}
            state["check_match"] = {}
            state["check_submitted"] = False
            state["check_result"] = None
            state["check_saved"] = False
            state["attempt_id"] = str(uuid4())
            st.rerun()

        if user_id:
            history = load_reading_scores(user_id)
            if history:
                with st.expander("📊 My Recent Reading Scores"):
                    for idx, row in enumerate(history, start=1):
                        date = str(row.get("completed_at", ""))[:10]
                        st.write(
                            f"{idx}. **{row.get('score', 0)} / "
                            f"{row.get('total', 5)}** "
                            f"({row.get('percentage', 0)}%) · {date}"
                        )
        return

    for item in CHECK:
        with st.container(border=True):
            st.markdown(f"**{item['question']}**")

            if item.get("type") == "match":
                for country in item["countries"]:
                    state["check_match"][country] = st.selectbox(
                        country,
                        ["Choose a tradition"] + item["traditions"],
                        index=(
                            item["traditions"].index(
                                state["check_match"].get(country)
                            ) + 1
                            if state["check_match"].get(country) in item["traditions"]
                            else 0
                        ),
                        key=f"reading_match_{country}",
                    )
                    if state["check_match"][country] == "Choose a tradition":
                        state["check_match"][country] = None
            else:
                state["check"][item["id"]] = st.radio(
                    "Choose one answer:",
                    item["options"],
                    index=None,
                    key=f"reading_check_{item['id']}",
                    label_visibility="collapsed",
                )

    ready = check_complete(state)

    if not ready:
        st.warning("Please answer all five questions before submitting.")

    if st.button(
        "✅ Submit Reading Check",
        type="primary",
        disabled=not ready,
        use_container_width=True,
        key="reading_submit_check",
    ):
        score = score_check(state)
        answers = collect_check_answers(state)

        result = {
            "attempt_id": state["attempt_id"],
            "user_id": user_id,
            "lesson_id": LESSON_ID,
            "activity_id": "reading-check",
            "score": score,
            "total": 5,
            "percentage": score * 20,
            "answers": answers,
            "completed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }

        store_local_reading_result(owner, result)

        if user_id:
            ok, _ = save_reading_score(result)
            state["check_saved"] = ok
        else:
            state["check_saved"] = False

        state["check_result"] = result
        state["check_submitted"] = True
        st.rerun()


def normalize_text(value):
    return (
        str(value)
        .strip()
        .lower()
        .replace("“", '"')
        .replace("”", '"')
        .replace("’", "'")
        .replace("‘", "'")
    )


def render_grammar(state):
    st.subheader("6️⃣ Find the Grammar!")
    st.write(
        "Find examples of dates, ordinal numbers, Why questions, and Because expressions "
        "in the passage."
    )

    for idx, (prompt, answer, feedback) in enumerate(GRAMMAR):
        with st.container(border=True):
            response = st.text_input(
                prompt,
                value=state["grammar"].get(str(idx), ""),
                key=f"reading_grammar_{idx}",
            )
            state["grammar"][str(idx)] = response

            if response:
                if normalize_text(response).rstrip(".") == normalize_text(answer).rstrip("."):
                    st.success(f"✅ Correct! {feedback}")
                else:
                    st.info(f"Look again in the passage. Hint: {feedback}")


def render_destinations(state):
    st.subheader("7️⃣ Destinations")
    st.write(
        "Explore the five countries mentioned in the passage. "
        "Click a red dot on the map to see the country name. "
        "Then select a destination below to view its flag and description."
    )

    marker_data = [
        {
            "country": item["country"],
            "flag": item["flag"],
            "lat": item["lat"],
            "lon": item["lon"],
        }
        for item in COUNTRIES
    ]

    markers_json = json.dumps(marker_data, ensure_ascii=False)

    # Bright, readable world map with clickable red markers.
    # This uses Streamlit's built-in HTML component, so no extra Python package is required.
    map_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8" />
        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0, maximum-scale=1.0"
        />
        <link
            rel="stylesheet"
            href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
        />
        <style>
            html, body {{
                margin: 0;
                padding: 0;
                background: #ffffff;
            }}

            #destination-map {{
                width: 100%;
                height: 520px;
                border: 1px solid #d9e0e7;
                border-radius: 14px;
                overflow: hidden;
                background: #dceef8;
            }}

            .leaflet-container {{
                font-family:
                    -apple-system,
                    BlinkMacSystemFont,
                    "Segoe UI",
                    Arial,
                    sans-serif;
                background: #dceef8;
            }}

            .leaflet-control-zoom a {{
                color: #253238 !important;
            }}

            .country-popup .leaflet-popup-content-wrapper {{
                border-radius: 14px;
                box-shadow: 0 6px 20px rgba(0, 0, 0, 0.18);
            }}

            .country-popup .leaflet-popup-content {{
                margin: 10px 14px;
                font-size: 16px;
                line-height: 1.4;
                white-space: nowrap;
            }}

            .country-name {{
                color: #20242a;
                font-weight: 700;
            }}
        </style>
    </head>
    <body>
        <div id="destination-map"></div>

        <script
            src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js">
        </script>

        <script>
            const map = L.map("destination-map", {{
                zoomControl: true,
                worldCopyJump: true,
                minZoom: 1,
                maxZoom: 6,
                zoomSnap: 0.25
            }}).setView([18, 20], 1.5);

            L.tileLayer(
                "https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png",
                {{
                    maxZoom: 19,
                    attribution: "&copy; OpenStreetMap contributors"
                }}
            ).addTo(map);

            const countries = {markers_json};

            countries.forEach((country) => {{
                const marker = L.circleMarker(
                    [country.lat, country.lon],
                    {{
                        radius: 9,
                        color: "#ffffff",
                        weight: 2,
                        opacity: 1,
                        fillColor: "#d9485f",
                        fillOpacity: 0.95
                    }}
                ).addTo(map);

                marker.bindPopup(
                    `<span class="country-name">${{country.flag}} ${{country.country}}</span>`,
                    {{
                        className: "country-popup",
                        closeButton: false,
                        offset: [0, -4]
                    }}
                );

                marker.on("click", function () {{
                    this.openPopup();
                }});

                marker.on("mouseover", function () {{
                    this.setRadius(11);
                }});

                marker.on("mouseout", function () {{
                    this.setRadius(9);
                }});
            }});
        </script>
    </body>
    </html>
    """

    components.html(
        map_html,
        height=540,
        scrolling=False,
    )

    st.caption(
        "🔴 Click a red dot to see the country name. "
        "Use the destination buttons below to open the birthday-tradition card."
    )

    cols = st.columns(5)
    for idx, country in enumerate(COUNTRIES):
        with cols[idx]:
            if st.button(
                f"{country['flag']} {country['country']}",
                key=f"reading_country_{country['code']}",
                use_container_width=True,
            ):
                state["country"] = country["code"]
                if country["code"] not in state["visited"]:
                    state["visited"].append(country["code"])

    selected = next(
        (
            item
            for item in COUNTRIES
            if item["code"] == state.get("country")
        ),
        None,
    )

    if selected:
        with st.container(border=True):
            st.markdown(
                f"## {selected['flag']} {selected['country']}"
            )
            st.markdown(f"**Birthday tradition:** {selected['tradition']}")
            st.markdown(f"**Evidence from the passage:** {selected['evidence']}")
            st.divider()
            st.markdown(
                f"**Birthday greeting in {selected['language']}:** "
                f"{selected['greeting']}"
            )

            if st.button(
                "🔊 Play the local birthday greeting",
                key=f"reading_greeting_{selected['code']}",
            ):
                play_audio(
                    selected["greeting"],
                    lang=selected["tts"],
                )

    st.caption(
        f"Visited: {len(state['visited'])} / {len(COUNTRIES)} destinations"
    )

    if len(state["visited"]) == len(COUNTRIES):
        st.success("🌍 Great job! You visited all five birthday destinations.")


def render_stage(user_id, owner, state):
    stage = state["stage"]

    if stage == 0:
        render_before_reading(state)
    elif stage == 1:
        render_read_listen(state)
    elif stage == 2:
        render_skimming(state)
    elif stage == 3:
        render_scanning(state)
    elif stage == 4:
        render_check(user_id, owner, state)
    elif stage == 5:
        render_grammar(state)
    elif stage == 6:
        render_destinations(state)


def render_footer_navigation(state):
    st.divider()
    left, middle, right = st.columns([1, 2, 1])

    with left:
        if st.button(
            "← Previous",
            disabled=state["stage"] == 0,
            use_container_width=True,
            key="reading_previous",
        ):
            state["stage"] -= 1
            st.rerun()

    with middle:
        st.caption(
            f"{state['stage'] + 1} / {len(STAGES)} · {STAGES[state['stage']]}"
        )

    with right:
        if st.button(
            "Next →",
            disabled=state["stage"] == len(STAGES) - 1,
            type="primary",
            use_container_width=True,
            key="reading_next",
        ):
            state["stage"] += 1
            st.rerun()


def render_reading():
    user_id, owner, state = ensure_state()

    render_header(state)
    render_navigation(state)
    render_stage(user_id, owner, state)
    render_footer_navigation(state)


if __name__ == "__main__":
    render_reading()
