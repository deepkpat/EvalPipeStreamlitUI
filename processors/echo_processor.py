"""Echo processor - simulates LLM responses for testing without API costs."""

import random
import time
from typing import Any, Dict

from processors.base import BaseProcessor


class EchoProcessor(BaseProcessor):
    """Simulates LLM processing without making actual API calls.

    Useful for testing the pipeline, demos, and UI development
    without incurring API costs.
    """

    MOCK_RESPONSES = [
        "This is a simulated response for: {input}",
        "Echo processing: {input}",
        "Mock answer for '{input}'",
        f"Processed at {time.strftime('%H:%M:%S')}: {{input}}",
    ]

    def process_row(self, row: Dict[str, Any], config: Any) -> Dict[str, Any]:
        try:
            input_text = row.get("prompt", row.get("input", str(row)))

            mock_response = random.choice(self.MOCK_RESPONSES).format(input=input_text)

            if hasattr(config, "echo_prefix") and config.echo_prefix:
                mock_response = f"{config.echo_prefix}: {mock_response}"

            if hasattr(config, "echo_delay") and config.echo_delay > 0:
                time.sleep(config.echo_delay)

            return {"success": True, "response": mock_response}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def validate_config(self, config: Any) -> bool:
        return True


echo_processor = EchoProcessor()
