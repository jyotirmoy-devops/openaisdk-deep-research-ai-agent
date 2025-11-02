# Deep Research

A small research orchestration app that plans web searches, runs them, synthesizes a long-form report, and can email the result. The UI is a simple Gradio frontend at `deep_research/deep_research.py`.

Repository layout (key files)
- deep_research/
  - .env.example — example env file
  - deep_research.py — Gradio UI and entrypoint
  - research_manager.py — orchestrates planning, searching, writing, and emailing
  - planner_agent.py — produces a WebSearchPlan
  - search_agent.py — runs web searches (uses Tavily)
  - writer_agent.py — composes the final report (ReportData)
  - email_agent.py — sends reports via SendGrid
  - openai_azure.py — Azure OpenAI client helper

Quick setup

1. Create and activate a virtual environment:
```sh
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (example; adjust as needed):
```sh
pip install -r requirements.txt
# If no requirements.txt:
pip install gradio python-dotenv openai tavily sendgrid pydantic
```

3. Configure environment variables.

Copy the example and fill in keys (do not commit your real keys):
```
cp deep_research/.env.example deep_research/.env
```

Required environment variables (place in `deep_research/.env`)
- AZURE_OPENAI_API_KEY — Azure OpenAI API key (used by `openai_azure.py`)
- TAVILY_API_KEY — Tavily API key (used by `search_agent.py`)
- SENDGRID_API_KEY — SendGrid API key (used by `email_agent.py`)
- (Optional) Any other env vars referenced in your local code

Example `.env` (DO NOT COMMIT):
```
AZURE_OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tv-...
SENDGRID_API_KEY=sg-...
```

Run the app

From the project root:
```sh
python deep_research/deep_research.py
```
The app will start a Gradio UI and print progress and a trace URL from `ResearchManager`.

Components & flow
- Planner (`planner_agent.py`) creates a search plan (queries, sources, constraints).
- Searcher (`search_agent.py`) executes web searches using the Tavily client and returns summarized results.
- Writer (`writer_agent.py`) synthesizes a long-form `ReportData` from search results and intermediate data.
- Email (`email_agent.py`) sends generated reports via SendGrid.
- Orchestrator (`research_manager.py`) coordinates the above, streams progress, and exposes a trace URL for debugging.

Notes & pointers
- The codebase expects an Azure deployment name (common default in examples: `"o1"`) when calling the Azure client helper in `openai_azure.py`.
- Check `deep_research/.env.example` for the canonical list of environment variables to set.
- If you modify dependencies, consider adding/updating `requirements.txt`.

Troubleshooting
- If keys fail, verify they are present in `deep_research/.env` and that the code loads them (the project uses python-dotenv in many entrypoints).
- For network or API errors, check logs printed to the terminal where you launched the app.
- If Gradio doesn't open automatically, the script prints a local URL you can open in your browser.

Contributing
- Open issues or PRs for bugs or improvements.
- Keep secrets out of commits; use `deep_research/.env` and `.gitignore`.

License
- Add or update a LICENSE file as appropriate for your project.