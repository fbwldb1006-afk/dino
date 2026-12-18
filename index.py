
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Dinosaur Hunter",
    page_icon="🦖",
    layout="wide"
)

game_file = Path(__file__).parent / "index.html"

if not game_file.exists():
    st.error("index.html 파일을 찾을 수 없습니다.")
else:
    html_code = game_file.read_text(encoding="utf-8")

    components.html(
        html_code,
        height=850,
        scrolling=False
    )
