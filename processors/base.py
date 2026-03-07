"""Abstract base processor - strategy pattern for extensibility."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pandas import DataFrame


class BaseProcessor(ABC):
    """Base class for all row processors.

    This follows the Strategy pattern - implement this to add
    new processing backends (LLM, rule-based, etc.).
    """

    @abstractmethod
    def process_row(self, row: Dict[str, Any], config: Any) -> Dict[str, Any]:
        """Process a single row and return result with response.

        Args:
            row: Dictionary representing a single CSV row
            config: Configuration object (LLMConfig)

        Returns:
            Dict with 'success' bool and 'response' string or 'error' string
        """
        pass

    @abstractmethod
    def validate_config(self, config: Any) -> bool:
        """Validate processor-specific configuration."""
        pass


class ProcessorRegistry:
    """Registry for processors - allows runtime switching between processors."""

    def __init__(self):
        self._processors: Dict[str, BaseProcessor] = {}

    def register(self, name: str, processor: BaseProcessor):
        self._processors[name] = processor

    def get(self, name: str) -> Optional[BaseProcessor]:
        return self._processors.get(name)

    def list_processors(self) -> list:
        return list(self._processors.keys())


global_processor_registry = ProcessorRegistry()
