
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Birthday English Trip | Reading",
    page_icon="✈️",
    layout="wide"
)


def render_reading():
    """
    Render the Reading section inside
    the existing single-page application.
    """

    html = Path(__file__).with_name(
        "reading.html"
    ).read_text(encoding="utf-8")

    components.html(
        html,
        height=1150,
        scrolling=True
    )


if __name__ == "__main__":
    render_reading()

