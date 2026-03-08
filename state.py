"""Centralized session state management for the app."""

import streamlit as st
from pandas import DataFrame
from typing import Optional


def init_state():
    """Initialize all session state variables if they don't exist."""
    defaults = {
        "csv_data": None,
        "csv_preview": None,
        "llm_endpoint": "",
        "api_key": "",
        "yaml_config": "",
        "selected_preset": "custom",
        "config_valid": False,
        "validation_error": None,
        "processing_results": None,
        "processed_count": 0,
        "is_processing": False,
        "processing_index": 0,
        "processing_complete": False,
        "current_tab": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def set_csv_data(df: DataFrame) -> None:
    """Store uploaded CSV data and create preview."""
    st.session_state.csv_data = df
    st.session_state.csv_preview = df.head(10)


def get_csv_data() -> Optional[DataFrame]:
    return st.session_state.csv_data


def get_csv_preview() -> Optional[DataFrame]:
    return st.session_state.csv_preview


def set_config(endpoint: str, api_key: str, yaml_config: str, preset: str) -> None:
    """Store configuration values."""
    st.session_state.llm_endpoint = endpoint or ""
    st.session_state.api_key = api_key or ""
    st.session_state.yaml_config = yaml_config or ""
    st.session_state.selected_preset = preset or "custom"


def set_validation_result(is_valid: bool, error: Optional[str] = None) -> None:
    """Store validation result."""
    st.session_state.config_valid = is_valid
    st.session_state.validation_error = error


def start_processing() -> None:
    """Mark processing as started."""
    st.session_state.is_processing = True
    st.session_state.processed_count = 0
    st.session_state.processing_results = []
    st.session_state.processing_index = 0


def get_processing_index() -> int:
    return st.session_state.processing_index


def increment_processing_index(count: int = 1) -> None:
    st.session_state.processing_index += count


def update_progress(result: dict) -> None:
    """Add a processing result and increment counter."""
    if st.session_state.processing_results is None:
        st.session_state.processing_results = []
    st.session_state.processing_results.append(result)
    st.session_state.processed_count += 1


def finish_processing() -> None:
    """Mark processing as complete."""
    st.session_state.is_processing = False
    st.session_state.processing_index = 0
    st.session_state.processing_complete = True


def reset_processing_state() -> None:
    """Reset processing state but keep CSV data and config."""
    st.session_state.is_processing = False
    st.session_state.processed_count = 0
    st.session_state.processing_results = []
    st.session_state.processing_index = 0
    st.session_state.processing_complete = False


def is_processing_complete() -> bool:
    return st.session_state.get("processing_complete", False)


def has_processing_results() -> bool:
    return (
        st.session_state.processing_results is not None
        and len(st.session_state.processing_results) > 0
    )


def reset_state() -> None:
    """Reset all state except persistent config."""
    endpoint = st.session_state.llm_endpoint
    api_key = st.session_state.api_key
    yaml_config = st.session_state.yaml_config
    selected_preset = st.session_state.selected_preset

    init_state()

    st.session_state.llm_endpoint = endpoint
    st.session_state.api_key = api_key
    st.session_state.yaml_config = yaml_config
    st.session_state.selected_preset = selected_preset


def has_csv() -> bool:
    return st.session_state.csv_data is not None


def is_configured() -> bool:
    if not st.session_state.config_valid:
        return False

    yaml_config = st.session_state.yaml_config
    if not yaml_config:
        return False

    if "provider: echo" in yaml_config:
        return True

    return st.session_state.llm_endpoint and st.session_state.api_key


def is_processing() -> bool:
    return st.session_state.is_processing


def get_results() -> list:
    return st.session_state.processing_results or []


def get_processed_count() -> int:
    return st.session_state.processed_count
