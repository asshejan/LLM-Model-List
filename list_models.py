import os
from dotenv import load_dotenv

load_dotenv()

with open("models_output.txt", "w", encoding="utf-8") as f:

    # ---------------- GEMINI ----------------
    try:
        import google.generativeai as genai

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            f.write("GEMINI ERROR: GEMINI_API_KEY not set in environment\n\n")
        else:
            genai.configure(api_key=api_key)
            f.write("=== GEMINI MODELS ===\n")

            for m in genai.list_models():
                if "generateContent" in m.supported_generation_methods:
                    f.write(f"{m.name} - {m.supported_generation_methods}\n")

            f.write("\n")

    except Exception as e:
        f.write(f"GEMINI ERROR: {e}\n\n")

    # ---------------- OPENAI ----------------
    try:
        from openai import OpenAI

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            f.write("OPENAI ERROR: OPENAI_API_KEY not set in environment\n\n")
        else:
            client = OpenAI(api_key=api_key)

            f.write("=== OPENAI MODELS ===\n")

            models = client.models.list()
            for m in models.data:
                f.write(f"{m.id}\n")

            f.write("\n")

    except Exception as e:
        f.write(f"OPENAI ERROR: {e}\n\n")

    # ---------------- CLAUDE (ANTHROPIC) ----------------
    try:
        import anthropic

        api_key = os.getenv("CLAUDE_API_KEY")
        f.write(f"CLAUDE API key length: {len(api_key) if api_key else 0}\n")
        if not api_key:
            f.write("CLAUDE ERROR: CLAUDE_API_KEY not set in environment\n\n")
        else:
            client = anthropic.Anthropic(api_key=api_key)

            f.write("=== CLAUDE MODELS ===\n")

            models = client.models.list()
            for m in models.data:
                f.write(f"{m.id}\n")

            f.write("\n")

    except Exception as e:
        f.write(f"CLAUDE ERROR: {e}\n\n")

    # ---------------- PERPLEXITY ----------------
    try:
        from openai import OpenAI

        api_key = os.getenv("PERPLEXITY_API_KEY")
        f.write(f"PERPLEXITY API key length: {len(api_key) if api_key else 0}\n")
        if not api_key:
            f.write("PERPLEXITY ERROR: PERPLEXITY_API_KEY not set in environment\n\n")
        else:
            client = OpenAI(
                api_key=api_key,
                base_url="https://api.perplexity.ai/v1"
            )

            f.write("=== PERPLEXITY MODELS ===\n")

            # Perplexity models (hardcoded as API may not support list)
            perplexity_models = [
                "llama-3.1-sonar-large-128k-online",
                "llama-3.1-sonar-large-128k-chat",
                "llama-3.1-sonar-small-128k-online",
                "llama-3.1-sonar-small-128k-chat",
                "llama-3.1-8b-instruct",
                "llama-3.1-70b-instruct",
                "llama-3.1-405b-instruct",
                "codellama-34b-instruct",
                "mistral-7b-instruct",
                "mixtral-8x7b-instruct"
            ]
            for m in perplexity_models:
                f.write(f"{m}\n")

            f.write("\n")

    except Exception as e:
        f.write(f"PERPLEXITY ERROR: {e}\n\n")