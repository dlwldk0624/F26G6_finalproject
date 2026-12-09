from datetime import datetime, timezone
from io import BytesIO
from uuid import uuid4

import streamlit as st
import pydeck as pdk
from gtts import gTTS

LESSON_ID = "Lesson 5"
STAGES = ["Before Reading", "Read / Listen", "Skimming", "Scanning",
          "Check", "Find the Grammar!", "Destinations"]

PASSAGE = [
    "It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.",
    "At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”",
    "The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”",
    "At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.",
    "In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”",
    "Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”",
]

# Question, choices, correct index, feedback
SKIM = [
    ("What is the main idea of the passage?", ["Hajun learns about birthday traditions from different countries.", "Hajun learns how to cook at camp.", "Hajun plans a trip to Germany."], 0, "The whole story is about Hajun’s birthday and traditions from five countries."),
    ("Which is the best title for the passage?", ["A Bowl of Noodles", "Hajun’s Birthday Around the World", "The Last Dinner at Camp"], 1, "This title covers the whole celebration, not just one event."),
]
SCAN = [
    ("When is Hajun’s birthday?", ["July 14th", "July 15th", "July 16th"], 1, "Paragraph 1: Tomorrow is July 15th."),
    ("How old is Hajun on his birthday?", ["Twelve", "Thirteen", "Fourteen"], 1, "Paragraph 2: You’re thirteen tomorrow!"),
    ("Who suggests having a party for Hajun?", ["Diego", "Lucas", "Mei"], 0, "Paragraph 1: Diego suggests having a party."),
    ("What does the camp cook give Hajun?", ["A cake", "Long noodles", "Seaweed soup"], 2, "Paragraph 3: The cook gives him seaweed soup."),
    ("Which country is connected with the piñata?", ["Brazil", "Mexico", "China"], 1, "Paragraph 5: Mexico is connected with the piñata."),
    ("How many candles are on the cake?", ["Five", "Fifteen", "Thirteen"], 2, "Paragraph 6: The cake has thirteen candles."),
]
CHECK = [
    ("Why does Lena stop Mei at dinner?", ["She wants to eat the cake first.", "An early birthday greeting brings bad luck in Germany.", "She does not know Hajun’s age."], 1, "Lena explains that an early birthday greeting brings bad luck in Germany."),
    ("True or False: Long noodles mean a long life, so Hajun should not cut them.", ["True", "False"], 0, "Mei explains that long noodles mean a long life."),
    ("Match each country with its birthday tradition.", ["Hitting a piñata", "Pulling the birthday person’s ear", "Eating seaweed soup"], [2, 0, 1], "Korea: seaweed soup; Mexico: piñata; Brazil: ear pulling."),
    ("Which sequence shows what happened on Hajun’s birthday?", ["Long noodles → seaweed soup → piñata", "Seaweed soup → long noodles → piñata", "Piñata → long noodles → seaweed soup"], 1, "Soup in the morning, noodles at lunch, and a piñata in the evening."),
    ("What makes this birthday special for Hajun?", ["He celebrates traditions from five countries.", "He leaves camp to visit five countries.", "He learns to make a piñata by himself."], 0, "Hajun says he has birthday traditions from five countries."),
]
GRAMMAR = [
    ("Find the date containing an ordinal number.", "July 15th", "15th is an ordinal number."),
    ("Find Mei’s Why question when Lena stops her.", "Why not?", "Mei asks why she should not greet Hajun early."),
    ("Find Lena’s Because expression.", "Because in Germany, an early ‘happy birthday’ brings bad luck", "Because introduces Lena’s reason."),
    ("Find Lucas’s short Why question about seaweed soup.", "Why?", "Lucas asks for a reason."),
    ("Find the Because sentence that answers Lucas.", "Because mothers eat it after they have a baby.", "Because introduces Hajun’s reason."),
    ("Find Hajun’s Why question about noodles.", "Why are they so long?", "Why asks about the length of the noodles."),
]
DISTRACTORS = ["Tomorrow", "thirteen tomorrow", "At lunch", "In the evening", "Finally", "thirteen candles"]

# code, country, flag, latitude, longitude, tradition, evidence, greeting, language, TTS locale
COUNTRIES = [
    ("de", "Germany", "🇩🇪", 51.16, 10.45, "An early birthday greeting brings bad luck.", "“Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says.", "Alles Gute zum Geburtstag!", "German", "de"),
    ("kr", "Korea", "🇰🇷", 36.50, 127.90, "People eat seaweed soup on birthdays. It reminds them of their moms.", "“In Korea, we eat seaweed soup on our birthday,” Hajun says.", "생일 축하해요!", "Korean", "ko"),
    ("cn", "China", "🇨🇳", 35.86, 104.20, "Long noodles mean a long life. People eat them on birthdays.", "“In China, we eat long noodles on birthdays.”", "生日快乐！", "Mandarin Chinese", "zh-CN"),
    ("mx", "Mexico", "🇲🇽", 23.63, -102.55, "People hit a piñata at birthday parties.", "“In Mexico, we hit a piñata at birthday parties.”", "¡Feliz cumpleaños!", "Spanish", "es"),
    ("br", "Brazil", "🇧🇷", -14.23, -51.93, "People pull the birthday person’s ear once for each year.", "“In Brazil, we pull the birthday person’s ear, once for each year!”", "Feliz aniversário!", "Brazilian Portuguese", "pt"),
]
GUIDES = ["What do you already know about birthdays?", "Listen while you read.", "Look for the big idea.", "Search for specific details.", "Use the passage to support your answers.", "Use what you learned in Learning Focus 1.", "Visit all five countries!"]

@st.cache_data(show_spinner=False, max_entries=32)
def make_audio(text, lang="en", tld="com"):
    buffer = BytesIO()
    gTTS(text=text, lang=lang, tld=tld, timeout=15).write_to_fp(buffer)
    return buffer.getvalue()


def play_audio(text, lang="en", tld="com", autoplay=False):
    try:
        with st.spinner("Preparing audio..."):
            data = make_audio(text, lang, tld)
        st.audio(data, format="audio/mp3", autoplay=autoplay)
    except Exception:
        st.warning("Audio is unavailable. Please try again or check your connection.")


def render_reading():
    user = st.session_state.get("user")
    user_id = user.get("id") if isinstance(user, dict) else getattr(user, "id", None)
    user_id = str(user_id) if user_id else None
    owner = user_id or "guest"
    if ("reading_state" not in st.session_state or
            st.session_state.reading_state["owner"] != owner):
        st.session_state.reading_state = dict(
            owner=owner, epoch=uuid4().hex, stage=0, done=set(),
            prediction=None, fulltext=False, focus=False, audio=None,
            autoplay=False, quizzes={}, grammar=0, grammar_try=0,
            country=None, visited=set(), map_full=False, map_rev=0,
            zoom=0.5, center=[10, 0], last_selection=(),
        )
    s = st.session_state.reading_state
    prefix = "reading_" + s["epoch"] + "_"
    nav_key = prefix + "nav"

    def go(stage):
