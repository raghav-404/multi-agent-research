# 🤖 Multi-Agent Research Assistant

A command-line report generator using three Groq-powered CrewAI agents: **Researcher → Analyst → Writer**. Enter a topic to generate a structured Markdown report from model knowledge.

## ✨ Features

- Sequential research, analysis, and writing roles.
- Interactive topic input.
- Print the report and save it to `research_report.md`.

## 🛠️ Stack

Python 3.13 · CrewAI · Groq · python-dotenv · uv

## 🚀 Run locally

From the repository root:

```bash
uv sync
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Then run:

```bash
uv run python main.py
```

Enter a topic when prompted. No web-search or source-verification tools are configured in this workflow.
