# Example Files

## test_data.csv

Sample CSV with 10 question-answer pairs. Contains:
- `prompt`: The question to ask the LLM
- `expected`: The expected answer for reference

## config.yaml

Example YAML configuration for processing the CSV. Uses:
- **provider**: openai
- **model**: gpt-4o-mini
- **prompt_template**: `Answer this question briefly: {prompt}` - uses the `prompt` column from CSV
- **response_column**: `llm_response` - the output column name

## How to Use

1. Start the app: `streamlit run main.py`
2. Upload `example/test_data.csv` in the Upload tab
3. In Configuration tab:
   - Select "custom" preset
   - Copy-paste the content of `config.yaml` into the YAML text area
   - Enter your OpenAI API key
   - Click "Validate Config"
4. Click "Run Processing" to process all rows
5. Download results from the Progress tab

## Testing without an API Key

To test the UI without an actual API call, you can mock the processor by adding a simple rule-based fallback in `processors/llm_processor.py` or using Ollama with a local server.
