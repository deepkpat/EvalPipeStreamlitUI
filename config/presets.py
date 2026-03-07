"""YAML configuration presets - registry pattern for extensibility."""

from config.models import get_default_yaml
from typing import Dict, Callable


class PresetRegistry:
    """Registry for YAML presets - allows easy addition of new presets."""

    def __init__(self):
        self._presets: Dict[str, str] = {}
        self._register_defaults()

    def _register_defaults(self):
        self.register("custom", get_default_yaml())
        self.register(
            "openai-gpt4",
            """provider: openai
model: gpt-4o-mini
temperature: 0.7
max_tokens: 1000
prompt_template: "Evaluate: {input}"
response_column: evaluation
""",
        )
        self.register(
            "anthropic-claude",
            """provider: anthropic
model: claude-3-haiku-20240307
temperature: 0.7
max_tokens: 1000
prompt_template: "Evaluate: {input}"
response_column: evaluation
""",
        )
        self.register(
            "ollama-llama",
            """provider: ollama
model: llama3.2
endpoint: http://localhost:11434/api/chat
temperature: 0.7
max_tokens: 1000
prompt_template: "Evaluate: {input}"
response_column: evaluation
""",
        )
        self.register(
            "echo-simulator",
            """provider: echo
echo_prefix: "[SIMULATED]"
echo_delay: 0.1
prompt_template: "{prompt}"
response_column: llm_response
""",
        )

    def register(self, name: str, yaml_content: str):
        self._presets[name] = yaml_content

    def get(self, name: str) -> str:
        return self._presets.get(name, self._presets["custom"])

    def list_presets(self) -> list:
        return list(self._presets.keys())


registry = PresetRegistry()


def get_preset(name: str) -> str:
    return registry.get(name)


def list_presets() -> list:
    return registry.list_presets()
