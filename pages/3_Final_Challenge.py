import streamlit as st
from datetime import datetime

LESSON_ID = "Lesson 5"

user = st.session_state.get("user")

READING_PASSAGE = """
It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.

At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”

The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”

At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.

In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”

Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”
"""

GRAMMAR_QUESTIONS = [
    {
        "id": "g1",
        "question": "Choose the best word to complete the dialogue.\n\nA: _________ is your sister's birthday?\nB: It’s on April 2nd.",
        "options": [
            "Why",
            "When",
            "Where",
            "What",
        ],
        "answer": "When",
    },
    {
        "id": "g2",
        "question": "Choose the best word to complete the sentence.\n\nWhy do you eat cake on your birthday?\n_________ it is sweet and delicious!",
        "options": [
            "When",
            "Because",
            "Where",
            "What",
        ],
        "answer": "Because",
    },
    {
        "id": "g3",
        "question": "Which sentence is grammatically correct?",
        "options": [
            "My birthday is in August 3.",
            "My birthday is on August 3th.",
            "My birthday is on August 3rd.",
            "My birthday is at August 3nd.",
        ],
        "answer": "My birthday is on August 3rd.",
    },
    {
        "id": "g4",
        "question": "What is the correct ordinal form of 12?",
        "options": [
            "12nd",
            "12rd",
            "12th",
            "12st",
        ],
        "answer": "12th",
    },
    {
        "id": "g5",
        "question": "Which preposition should be used before a specific date?\n\nMy birthday is ______ July 15th.",
        "options": [
            "in",
            "on",
            "at",
            "from",
        ],
        "answer": "on",
    },
]

READING_QUESTIONS = [
    {
        "id": "r1",
        "skill": "Skimming",
        "question": "What is the main idea of the passage?",
        "options": [
            "Hajun learns about birthday traditions from different countries.",
            "Hajun learns how to cook at camp.",
            "Hajun plans a trip to Germany.",
        ],
        "answer": "Hajun learns about birthday traditions from different countries.",
    },
    {
        "id": "r2",
        "skill": "Scanning",
        "question": "When is Hajun’s birthday?",
        "options": [
            "July 14th",
            "July 15th",
            "July 16th",
        ],
        "answer": "July 15th",
    },
    {
        "id": "r3",
        "skill": "Scanning",
        "question": "Which country is connected with the piñata?",
        "options": [
            "Brazil",
            "Mexico",
            "China",
        ],
        "answer": "Mexico",
    },
    {
        "id": "r4",
        "skill": "Reading Comprehension",
        "question": "Why does Lena stop Mei from saying 'Happy birthday' early?",
        "options": [
            "She wants to eat the cake first.",
            "An early birthday greeting brings bad luck in Germany.",
            "She does not know Hajun’s age.",
        ],
        "answer": "An early birthday greeting brings bad luck in Germany.",
    },
    {
        "id": "r5",
        "skill": "Reading Comprehension",
        "question": "What makes this birthday special for Hajun?",
        "options": [
            "He celebrates traditions from five countries.",
            "He travels to five different countries.",
            "He makes a piñata by himself.",
        ],
        "answer": "He celebrates traditions from five countries.",
    },
]

ALL_QUESTIONS = GRAMMAR_QUESTIONS + READING_QUESTIONS

if "final_challenge_answers" not in st.session_state:
    st.session_state.final_challenge_answers = {}

if "final_challenge_index" not in st.session_state:
    st.session_state.final_challenge_index = 0

if "final_challenge_submitted" not in st.session_state:
    st.session_state.final_challenge_submitted = False

if "final_challenge_result" not in st.session_state:
    st.session_state.final_challenge_result = None

if "final_challenge_attempt" not in st.session_state:
    st.session_state.final_challenge_attempt = 1

if "challenge_results_history" not in st.session_state:
    st.session_state.challenge_results_history = []
