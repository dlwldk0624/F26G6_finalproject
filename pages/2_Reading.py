from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Birthday English Trip | Reading",
    page_icon="✈️",
    layout="wide"
)


def render_reading():
    """Render the Reading section inside the application."""

    html_path = Path(__file__).resolve().with_name(
        "reading.html"
    )

    # Check whether the HTML file exists
    if not html_path.is_file():
        st.error(
            "The reading.html file could not be found. "
            "Please make sure reading.py and reading.html "
            "are in the same folder."
        )
        return

    # Read the HTML source
    try:
        html = html_path.read_text(encoding="utf-8")

    except (OSError, UnicodeError) as e:
        st.error("The Reading page could not be loaded.")
        st.caption(f"Error: {e}")
        return

    # Render the Reading page
    components.html(
        html,
        height=1150,
        scrolling=True
    )


if __name__ == "__main__":
    render_reading()
