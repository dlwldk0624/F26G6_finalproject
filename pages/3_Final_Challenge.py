import logging
from datetime import datetime, timezone
from uuid import uuid4

import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
RESULTS_PAGE = "pages/4_My_Results.py"
FINAL_RESULTS_TABLE = "final_challenge_results"
logger = logging.getLogger(__name__)

READING_PASSAGE = """
It is the last week of the International Youth Camp. Tomorrow is July 15th. It is Hajun’s birthday! That evening, his friends make a secret plan. “Let’s have a party for Hajun,” says Diego.

At dinner, Mei says, “Happy birthday, Hajun! You’re thirteen tomorrow!” Lena stops her. “No, no! Don’t say it early!” “Why not?” Mei asks. “Because in Germany, an early ‘happy birthday’ brings bad luck,” Lena says. Everyone laughs. “Okay, let’s wait until tomorrow!”

The next morning, Hajun gets a surprise. The camp cook gives him a bowl of seaweed soup. “In Korea, we eat seaweed soup on our birthday,” Hajun says. “Why?” asks Lucas. “Because mothers eat it after they have a baby. It reminds us of our moms.”

At lunch, Mei brings a big bowl of long noodles. “In China, we eat long noodles on birthdays.” “Why are they so long?” Hajun asks. “Long noodles mean a long life. So don’t cut them!” Hajun eats a very long noodle. Everyone claps.

In the evening, Diego hangs a colorful piñata. “In Mexico, we hit a piñata at birthday parties.” Hajun covers his eyes and swings a stick. Pop! Candy falls everywhere. Then Lucas gently pulls Hajun’s ear. “One, two, three … thirteen!” “Ouch! What are you doing?” “In Brazil, we pull the birthday person’s ear, once for each year!”

Finally, the friends bring a cake with thirteen candles. “Make a wish!” they shout. Hajun closes his eyes and makes a wish. Then he blows out the candles. “This is my best birthday! I have birthday traditions from five countries.” Lena smiles. “Now I can say it. Happy birthday, Hajun!”
""".strip()

GRAMMAR_QUESTIONS = [
    {
        "id": "g1",
        "skill": "When questions",
        "question": (
            "Choose the best question word.\n\n"
            "A: ______ is the school concert?  \n"
            "B: It’s on June 18th."
        ),
        "options": ["Why", "When", "Where", "What"],
        "answer": "When",
        "explanation": "When asks about a time or date.",
    },
    {
        "id": "g2",
        "skill": "Why / Because",
        "question": (
            "Complete the dialogue.\n\n"
            "A: Why do you like birthday parties?  \n"
            "B: ______ I can spend time with my friends."
        ),
        "options": ["When", "Where", "Because", "What"],
        "answer": "Because",
        "explanation": "Because introduces a reason.",
    },
    {
        "id": "g3",
        "skill": "Dates and ordinal numbers",
        "question": "Which sentence is grammatically correct?",
        "options": [
            "The party is on October 21th.",
            "The party is in October 21st.",
            "The party is at October 21nd.",
            "The party is on October 21st.",
        ],
        "answer": "The party is on October 21st.",
        "explanation": (
            "Use on for an event on a specific date. "
            "The ordinal form of 21 is 21st."
        ),
    },
    {
        "id": "g4",
        "skill": "Ordinal numbers",
        "question": "What is the correct ordinal form of 12?",
        "options": ["12nd", "12th", "12rd", "12st"],
        "answer": "12th",
        "explanation": "The ordinal form of 12 is twelfth (12th).",
    },
    {
        "id": "g5",
        "skill": "Prepositions of time",
        "question": (
            "Choose the correct preposition.\n\n"
            "Our class party is ______ September 8th."
        ),
        "options": ["in", "at", "from", "on"],
        "answer": "on",
        "explanation": (
            "Use on when saying that an event happens on a specific date."
        ),
    },
]

READING_QUESTIONS = [
    {
        "id": "r1",
        "skill": "Skimming",
        "question": "Which sentence best summarizes the story?",
        "options": [
