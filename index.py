import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="공룡 사냥 게임",
    layout="wide"
)

st.title("🦖 공룡 사냥 게임")

html_code = Path("index.html").read_text(encoding="utf-8")

components.html(
    html_code,
    height=650,
    scrolling=False
)
