"""Tab 2: Configuration settings."""

import streamlit as st
from state import (
    set_config,
    set_validation_result,
    has_csv,
    is_configured,
    st,
)
from config.presets import get_preset, list_presets
from config.loader import validate_config


def render():
    """Render the configuration tab."""
    st.header("Configuration")

    if not has_csv():
        st.warning("Please upload a CSV file first in the Upload tab.")
        return

    presets = list_presets()
    current_preset = st.session_state.selected_preset or "custom"
    default_index = presets.index(current_preset) if current_preset in presets else 0

    selected_preset = st.selectbox(
        "Configuration Preset",
        presets,
        index=default_index,
    )

    if selected_preset != (st.session_state.selected_preset or "custom"):
        st.session_state.selected_preset = selected_preset
        st.session_state.yaml_config = get_preset(selected_preset)

    current_yaml = st.session_state.yaml_config or get_preset(selected_preset)
    yaml_config = st.text_area(
        "YAML Configuration",
        value=current_yaml,
        height=200,
        help="YAML configuration for LLM processing",
    )

    llm_endpoint = st.text_input(
        "LLM Endpoint",
        value=st.session_state.llm_endpoint or "",
        placeholder="https://api.openai.com/v1",
        help="Base URL for LLM API (not needed for echo)",
    )

    api_key = st.text_input(
        "API Key",
        value=st.session_state.api_key or "",
        type="password",
        help="Your API key for authentication (not needed for echo)",
    )

    if st.button("Validate Config", type="secondary"):
        valid, error = validate_config(yaml_config)
        set_validation_result(valid, error)
        if valid:
            set_config(llm_endpoint, api_key, yaml_config, selected_preset)
            st.success(
                "Configuration valid! Go to the 'Progress' tab to start processing."
            )
        else:
            st.error(f"Validation error: {error}")

    if st.session_state.validation_error:
        st.error(f"Error: {st.session_state.validation_error}")
    elif st.session_state.config_valid:
        st.success("Configuration validated successfully")
        st.info("Go to the 'Progress' tab to start processing.")
