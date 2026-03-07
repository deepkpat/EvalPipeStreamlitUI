# EvalPipe - LLM Evaluation Pipeline

A modular Streamlit application for evaluating LLM responses on CSV data. Upload a CSV, configure your LLM settings, and process rows to get results with a generated output file.

## Features

- CSV upload with preview (first 10 rVows)
- YAML-based configuration with presets (OpenAI, Anthropic, Ollama)
- Config validation before processing
- Real-time progress tracking
- Live preview of completed rows
- Summary statistics and CSV download

## Quick Start

```bash
cd /home/deepkpat/deepkpat/skill-set/litstream
streamlit run main.py
```

## Architecture

```
litstream/
├── main.py                    # App entry point, tab orchestration
├── state.py                   # Centralized session state management
├── config/
│   ├── models.py              # Pydantic configuration models
│   ├── presets.py             # YAML presets registry
│   └── loader.py              # Config loading & validation
├── processors/
│   ├── base.py                # Abstract processor (Strategy pattern)
│   └── llm_processor.py      # LLM API implementations
├── utils/
│   └── csv_utils.py           # CSV processing utilities
└── views/
    ├── upload_view.py         # Tab 1: CSV upload & preview
    ├── config_view.py         # Tab 2: Configuration settings
    └── progress_view.py      # Tab 3: Progress & results
```

### Key Design Patterns

| Pattern | Location | Purpose |
|---------|----------|---------|
| **Strategy** | `processors/base.py` | Swap processing backends (LLM, rule-based, etc.) |
| **Registry** | `config/presets.py`, `processors/base.py` | Dynamic preset/processor lookup |
| **Centralized State** | `state.py` | Single source of truth for session data |

### Data Flow

```
User Action → View → State Update → Processor → State Update → View Re-render
```

## YAML Configuration

```yaml
provider: openai        # openai, anthropic, ollama
model: gpt-4o-mini
endpoint: null         # optional override
temperature: 0.7
max_tokens: 1000
prompt_template: "Evaluate: {input}"
response_column: evaluation
```

### Presets

- **custom** - Default template
- **openai-gpt4** - OpenAI GPT-4o-mini
- **anthropic-claude** - Anthropic Claude 3 Haiku
- **ollama-llama** - Ollama Llama 3.2 (localhost)

## Extending the Project

### Adding a New Preset

Edit `config/presets.py`:

```python
self.register("my-preset", """provider: openai
model: gpt-4o
temperature: 0.5
max_tokens: 500
prompt_template: "Custom: {input}"
response_column: result
""")
```

### Adding a New Processor

1. Create a new class in `processors/` extending `BaseProcessor`
2. Implement `process_row()` and `validate_config()`
3. Register in the processor registry

```python
from processors.base import BaseProcessor

class MyProcessor(BaseProcessor):
    def process_row(self, row, config):
        # Your logic here
        return {"success": True, "response": "..."}
    
    def validate_config(self, config):
        return True

global_processor_registry.register("my_processor", MyProcessor())
```

## Requirements

- Python 3.12+
- Streamlit 1.55+
- pandas, pyyaml, pydantic, requests
