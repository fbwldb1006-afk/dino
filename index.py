
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Dinosaur Hunter",
    page_icon="🦖",
    layout="wide"
)

html_path = Path(__file__).parent / "index.html"

if html_path.exists():
    components.html(
        html_path.read_text(encoding="utf-8"),
        height=850,
        scrolling=False
    )
else:
    st.error("index.html 파일이 없습니다.")
