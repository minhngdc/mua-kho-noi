"""Mùa Khô Nói · Salt & Rice (Nhóm 6, P12, Data Visualization UEH).
The product is one self-contained HTML page (index.html). This Streamlit app only serves it, so the
same file works offline (open index.html) and online (Streamlit Community Cloud)."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Mùa Khô Nói · Salt & Rice", page_icon="🌾", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("""<style>
#MainMenu, header, footer {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
iframe {display: block;}
</style>""", unsafe_allow_html=True)

ROOT = Path(__file__).parent
version = st.query_params.get("v", "2")                 # ?v=1 shows the V1 page kept for comparison
page = ROOT / ("v1/index.html" if version == "1" else "index.html")
if not page.exists():
    page = ROOT / "index.html"
components.html(page.read_text(encoding="utf-8"), height=960, scrolling=True)
