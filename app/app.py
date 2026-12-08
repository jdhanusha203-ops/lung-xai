import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent))

import streamlit as st
from utils.i18n import t, LANGUAGES

st.set_page_config(page_title="Lung XAI", page_icon="🫁", layout="wide")

if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

codes = list(LANGUAGES.keys())
choice = st.sidebar.selectbox(
    t("language"),
    codes,
    index=codes.index(st.session_state["lang"]),
    format_func=lambda c: LANGUAGES[c],
)
if choice != st.session_state["lang"]:
    st.session_state["lang"] = choice
    st.rerun()

st.title(t("app_title"))

scan = st.radio(
    t("select_scan_type"),
    ["xray", "ct"],
    format_func=lambda k: t(k),
    horizontal=True,
)

st.warning(t("disclaimer"))
