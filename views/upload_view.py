"""Tab 1: CSV Upload and Preview."""

import streamlit as st
import pandas as pd
from state import set_csv_data, get_csv_preview, has_csv


def render():
    """Render the upload tab."""
    st.header("Upload CSV")

    uploaded_file = st.file_uploader(
        "Choose a CSV file", type="csv", help="Upload a CSV file with data to process"
    )

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            set_csv_data(df)
            st.success(f"Loaded {len(df)} rows")
        except Exception as e:
            st.error(f"Error loading CSV: {e}")
            return

    if has_csv():
        preview = get_csv_preview()
        if preview is not None:
            st.subheader("Preview (first 10 rows)")
            st.dataframe(preview, use_container_width=True)

            st.info("Go to the 'Configuration' tab to set up LLM processing.")
    else:
        st.info("Please upload a CSV file to get started.")
