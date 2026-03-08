# AI Models Lister

This script lists available models from various AI providers: Google Gemini, OpenAI, Anthropic Claude, and Perplexity.

## Prerequisites

- Python 3.8+
- API keys for the providers you want to use

## Installation

1. Clone or download the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Setup

1. Copy `.env.example` to `.env`
2. Fill in your API keys:
   - `GEMINI_API_KEY`: From [Google AI Studio](https://aistudio.google.com/app/apikey)
   - `OPENAI_API_KEY`: From [OpenAI](https://platform.openai.com/api-keys)
   - `CLAUDE_API_KEY`: From [Anthropic](https://console.anthropic.com/)
   - `PERPLEXITY_API_KEY`: From [Perplexity](https://www.perplexity.ai/api)

## Usage

Run the script:
```bash
python list_models.py
```

The output will be written to `models_output.txt`

## Output

The script generates `models_output.txt` with sections for each provider's models.

For providers without valid keys, it will show error messages.