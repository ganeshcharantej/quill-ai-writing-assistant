# Quill — AI Writing Assistant

Quill is a lightweight, streaming AI writing assistant built with Python, Streamlit, and a modular multi-provider backend supporting both **OpenAI** and **Google Gemini**.

Designed with a warm, editorial aesthetic (`#F9F8F6` background, `#FFFFFF` cards, `#141413` ink, and `#C2410C` burnt-orange accents), it provides tailored prompt templates, live streaming responses, and instant output format conversion without extra API calls.

---

## Features

- **4 Built-In Writing Tasks**
  - **Blog Post:** Generate structured articles tailored to a topic, target audience, tone, word count, and keywords.
  - **Email Draft:** Produce concise, ready-to-send emails with subject lines and key talking points.
  - **Code Explainer:** Break down code snippets step by step for beginner to expert skill levels.
  - **Social Post:** Create platform-native posts for LinkedIn, X (Twitter), or Instagram with optional hashtags and emojis.
- **Multi-Provider Support:** Seamlessly switch between **OpenAI** (`gpt-4o`, `gpt-4o-mini`) and **Google Gemini** (`gemini-2.5-flash`, `gemini-2.5-pro`).
- **Fine-Grained Generation Controls:** Choose between **Task default**, **Precise** (`0.2`), **Balanced** (`0.7`), **Creative** (`1.1`), or **Custom** temperature presets, plus output structure preferences (`auto`, `headings`, `bullets`, `paragraphs`).
- **Live Streaming & Format Conversion:** Streams text in real time in Markdown and lets you switch between **Markdown**, **Plain text**, and **HTML**—and download the result—without re-running the model.

---

## Project Structure

```text
ai_writer/
├── app.py                  # Streamlit UI, sidebar controls, and streaming output
├── config.py               # Provider registry, model lists, and temperature presets
├── formatter.py            # Structure rules and Markdown → Plain/HTML conversion
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Keeps .env, .venv, and caches out of Git
├── .streamlit/
│   └── config.toml         # Custom Quill warm editorial theme
├── providers/
│   ├── __init__.py         # Provider factory
│   ├── base.py             # Abstract LLMProvider interface
│   ├── openai_provider.py  # OpenAI streaming client
│   └── gemini_provider.py  # Google Gemini streaming client
└── templates/
    ├── __init__.py         # Task registry
    ├── blog.py             # Blog post prompt builder
    ├── email.py            # Email draft prompt builder
    ├── code_explain.py     # Code explainer prompt builder
    └── social.py           # Social post prompt builder
