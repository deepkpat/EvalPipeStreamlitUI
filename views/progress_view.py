"""Tab 3: Progress and Results."""

import streamlit as st
from datetime import datetime

from config.loader import parse_config
from processors.llm_processor import llm_processor
from state import (
    finish_processing,
    get_csv_data,
    get_processed_count,
    get_processing_index,
    get_results,
    has_csv,
    has_processing_results,
    increment_processing_index,
    is_processing,
    is_processing_complete,
    reset_processing_state,
    reset_state,
    start_processing,
    update_progress,
)
from utils.csv_utils import (
    add_results_to_dataframe,
    calculate_summary,
    dataframe_to_csv,
)

BATCH_SIZE = 4


def get_timestamped_filename(prefix: str = "results") -> str:
    return f"{prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"


def start_processing_callback():
    start_processing()


def run_again_callback():
    reset_processing_state()
    start_processing()


def reset_all_callback():
    reset_state()


def process_batch():
    """Process a batch of rows and return whether more work remains."""
    df = get_csv_data()
    if df is None:
        return False

    config_yaml = st.session_state.yaml_config
    _, config, _ = parse_config(config_yaml)
    config.api_key = st.session_state.api_key

    total_rows = len(df)
    current_index = get_processing_index()
    rows = df.to_dict("records")

    end_index = min(current_index + BATCH_SIZE, total_rows)

    for i in range(current_index, end_index):
        row = rows[i]
        result = llm_processor.process_row(row, config)
        update_progress(result)

    increment_processing_index(end_index - current_index)

    return end_index < total_rows


def render():
    """Render the progress tab."""
    st.header("Processing Progress")

    if not has_csv():
        st.warning("Please upload a CSV file first.")
        return

    df = get_csv_data()
    total_rows = len(df)
    processed = get_processed_count()
    results = get_results()

    if processed == 0 and not is_processing() and not has_processing_results():
        st.info("Click 'Start Processing' to begin.")
        st.button(
            "Start Processing", type="primary", on_click=start_processing_callback
        )

    elif is_processing():
        has_more = process_batch()

        current_processed = get_processed_count()
        progress = current_processed / total_rows if total_rows > 0 else 0

        st.progress(progress)
        st.text(f"Processed {current_processed} of {total_rows} rows")

        if has_more:
            st.rerun()
        else:
            finish_processing()
            st.rerun()

    elif has_processing_results():
        config_yaml = st.session_state.yaml_config
        _, config, _ = parse_config(config_yaml)

        if is_processing_complete():
            st.progress(1.0)
            st.success(f"Processing complete! {processed} rows processed.")
        else:
            st.warning(
                f"Processing interrupted. Showing partial results for {processed} of {total_rows} rows."
            )

        result_df = add_results_to_dataframe(df.copy(), results, config.response_column)
        summary = calculate_summary(result_df, config.response_column)

        st.subheader("Summary")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Rows", summary["total_rows"])
        col2.metric("Successful", summary["successful"])
        col3.metric("Failed", summary["failed"])

        st.metric("Success Rate", f"{summary['success_rate']:.1f}%")

        st.subheader("Preview")
        preview = result_df.head(10)
        st.dataframe(preview, use_container_width=True)

        csv_data = dataframe_to_csv(result_df)
        st.download_button(
            label="Download Results CSV",
            data=csv_data,
            file_name=get_timestamped_filename("results"),
            mime="text/csv",
        )

        st.divider()
        col1, col2 = st.columns(2)
        with col1:
            st.button(
                "Run Again", on_click=run_again_callback, use_container_width=True
            )
        with col2:
            st.button(
                "Reset All", on_click=reset_all_callback, use_container_width=True
            )
