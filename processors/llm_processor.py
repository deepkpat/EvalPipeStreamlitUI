"""LLM processor implementation - handles API calls to various providers."""

import requests
from typing import Any, Dict
from processors.base import BaseProcessor
from processors.echo_processor import echo_processor


class LLMProcessor(BaseProcessor):
    """Processes rows by calling LLM APIs.

    Currently supports: openai, anthropic, ollama, echo
    """

    PROVIDER_ENDPOINTS = {
        "openai": "https://api.openai.com/v1/chat/completions",
        "anthropic": "https://api.anthropic.com/v1/messages",
        "ollama": "http://localhost:11434/api/chat",
    }

    def process_row(self, row: Dict[str, Any], config: Any) -> Dict[str, Any]:
        if config.provider == "echo":
            return echo_processor.process_row(row, config)

        try:
            prompt = config.prompt_template.format(**row)
            response = self._call_api(config, prompt)
            return {"success": True, "response": response}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def validate_config(self, config: Any) -> bool:
        if config.provider == "echo":
            return True
        return config.provider in self.PROVIDER_ENDPOINTS or config.endpoint

    def _call_api(self, config: Any, prompt: str) -> str:
        if config.provider == "openai":
            return self._call_openai(config, prompt)
        elif config.provider == "anthropic":
            return self._call_anthropic(config, prompt)
        elif config.provider == "ollama":
            return self._call_ollama(config, prompt)
        else:
            raise ValueError(f"Unknown provider: {config.provider}")

    def _call_openai(self, config: Any, prompt: str) -> str:
        endpoint = config.endpoint or self.PROVIDER_ENDPOINTS["openai"]
        headers = {
            "Authorization": f"Bearer {config.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": config.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": config.temperature,
            "max_tokens": config.max_tokens,
        }
        response = requests.post(endpoint, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

    def _call_anthropic(self, config: Any, prompt: str) -> str:
        endpoint = config.endpoint or self.PROVIDER_ENDPOINTS["anthropic"]
        headers = {
            "x-api-key": config.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }
        payload = {
            "model": config.model,
            "max_tokens": config.max_tokens,
            "messages": [{"role": "user", "content": prompt}],
        }
        response = requests.post(endpoint, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()["content"][0]["text"]

    def _call_ollama(self, config: Any, prompt: str) -> str:
        endpoint = config.endpoint or self.PROVIDER_ENDPOINTS["ollama"]
        payload = {
            "model": config.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": config.temperature,
            "options": {"num_predict": config.max_tokens},
        }
        response = requests.post(endpoint, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()["message"]["content"]


llm_processor = LLMProcessor()
