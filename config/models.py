"""Pydantic models for configuration validation."""

from pydantic import BaseModel, Field
from typing import Optional


class LLMConfig(BaseModel):
    """Configuration for LLM processing."""

    provider: str = Field(
        ..., description="LLM provider: openai, anthropic, ollama, echo"
    )
    model: Optional[str] = Field(None, description="Model name to use")
    endpoint: Optional[str] = Field(None, description="Custom API endpoint override")
    temperature: float = Field(0.7, ge=0.0, le=2.0, description="Sampling temperature")
    max_tokens: int = Field(1000, ge=1, description="Maximum tokens to generate")
    prompt_template: str = Field(
        ..., description="Prompt template with {input} placeholder"
    )
    response_column: str = Field(
        "evaluation", description="Output column name for responses"
    )
    echo_prefix: Optional[str] = Field(None, description="Prefix for echo responses")
    echo_delay: float = Field(
        0.0, ge=0.0, description="Delay in seconds for echo simulation"
    )
    api_key: Optional[str] = Field(None, description="API key for LLM provider")

    class Config:
        extra = "allow"


def get_default_yaml() -> str:
    """Return a default YAML configuration template."""
    return """provider: openai
model: gpt-4o-mini
# endpoint: https://api.openai.com/v1/chat/completions  # optional override
temperature: 0.7
max_tokens: 1000
prompt_template: "Evaluate the following: {input}"
response_column: evaluation
"""
