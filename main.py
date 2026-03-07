"""Main application entry point - Streamlit app orchestration."""

import streamlit as st

from state import init_state
from views.config_view import render as render_config
from views.progress_view import render as render_progress
from views.upload_view import render as render_upload

st.set_page_config(
    page_title="EvalPipe - LLM Evaluation Pipeline",
    page_icon="",
    layout="wide",
)

init_state()

st.title("EvalPipe")
st.caption("LLM Evaluation Pipeline")

tabs = st.tabs(["Upload", "Configuration", "Progress"])

with tabs[0]:
    render_upload()

with tabs[1]:
    render_config()

with tabs[2]:
    render_progress()

if "current_tab" in st.session_state:
    st.session_state.current_tab = 0
