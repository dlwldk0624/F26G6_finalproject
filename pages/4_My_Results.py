import logging
from datetime import datetime, timezone
from uuid import uuid4

import pandas as pd
import streamlit as st
from streamlit.errors import StreamlitAPIException

LESSON_ID = "Lesson 5"
CHALLENGE_PAGE = "pages/3_Final_Challenge.py"
HOME_PAGE = "app.py"

FINAL_RESULTS_TABLE = "final_challenge_results"
READING_SCORES_TABLE = "reading_scores"
GRAMMAR_SCORES_TABLE = "grammar_scores"

logger = logging.getLogger(__name__)

REVIEW_ITEMS = [
    (
        "g1",
        "Choose the best question word.\n\nA: ______ is the school concert?  \nB: It’s on June 18th.",
        ["Why", "When", "Where", "What"],
        "When",
        "When asks about a time or date.",
    ),
    (
        "g2",
        "Complete the dialogue.\n\nA: Why do you like birthday parties?  \nB: ______ I can spend time with my friends.",
        ["When", "Where", "Because", "What"],
        "Because",
        "Because introduces a reason.",
    ),
    (
        "g3",
        "Which sentence is grammatically correct?",
        [
            "The party is on October 21th.",
            "The party is in October 21st.",
            "The party is at October 21nd.",
            "The party is on October 21st.",
        ],
        "The party is on October 21st.",
        "Use on for an event on a specific date. The ordinal form of 21 is 21st.",
    ),
    (
        "g4",
        "What is the correct ordinal form of 12?",
        ["12nd", "12th", "12rd", "12st"],
        "12th",
        "The ordinal form of 12 is twelfth (12th).",
    ),
    (
        "g5",
        "Choose the correct preposition.\n\nOur class party is ______ September 8th.",
        ["in", "at", "from", "on"],
        "on",
        "Use on when saying that an event happens on a specific date.",
    ),
    (
        "r1",
        "Which sentence best summarizes the story?",
        [
            "Hajun learns how to prepare food for a camp dinner.",
            "Hajun enjoys a birthday celebration with traditions from five countries.",
            "Hajun and his friends travel to five countries.",
        ],
        "Hajun enjoys a birthday celebration with traditions from five countries.",
        "The whole story describes birthday traditions shared by Hajun’s friends.",
    ),
    (
        "r2",
        "Who brings the long noodles at lunch?",
        ["Lena", "Diego", "Mei"],
        "Mei",
        "Paragraph 4: At lunch, Mei brings a big bowl of long noodles.",
    ),
    (
        "r3",
        "What does Lucas do in the evening?",
        [
            "He pulls Hajun’s ear.",
            "He hangs a piñata.",
            "He brings seaweed soup.",
        ],
        "He pulls Hajun’s ear.",
        "Paragraph 5: Lucas gently pulls Hajun’s ear.",
    ),
    (
        "r4",
        "Why does seaweed soup remind Hajun of his mom?",
        [
            "Because his mom makes long noodles.",
            "Because his mom works at the camp.",
            "Because mothers eat it after they have a baby.",
        ],
