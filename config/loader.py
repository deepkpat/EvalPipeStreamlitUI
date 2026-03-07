"""Configuration loading and validation."""

import yaml
from typing import Tuple, Optional
from config.models import LLMConfig


def validate_yaml(yaml_str: str) -> Tuple[bool, Optional[str]]:
    """Validate YAML syntax only (not endpoint connectivity)."""
    try:
        yaml.safe_load(yaml_str)
        return True, None
    except yaml.YAMLError as e:
        return False, str(e)


def parse_config(yaml_str: str) -> Tuple[bool, Optional[LLMConfig], Optional[str]]:
    """Parse and validate the YAML configuration into a Pydantic model."""
    valid, error = validate_yaml(yaml_str)
    if not valid:
        return False, None, error

    try:
        data = yaml.safe_load(yaml_str)
        config = LLMConfig(**data)
        return True, config, None
    except Exception as e:
        return False, None, str(e)


def validate_config(yaml_str: str) -> Tuple[bool, Optional[str]]:
    """Full validation - syntax + schema."""
    valid, error = validate_yaml(yaml_str)
    if not valid:
        return False, error

    _, _, parse_error = parse_config(yaml_str)
    if parse_error:
        return False, parse_error

    return True, None
