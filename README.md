# AI Article Writer (CrewAI + Streamlit)

A multi-agent app: a Planner outlines, a Writer drafts, and an Editor polishes the article.

## Run (Python 3.10 - 3.13)
    python -m venv .venv
    .venv\Scripts\activate        # Linux/Mac: source .venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env        # Linux/Mac: cp .env.example .env
    streamlit run app.py

Get a free key at https://aistudio.google.com/apikey and put it in `.env`.

## Files
- `app.py`: user interface
- `crew.py`: agents and tasks

## Limitation
The agents have no web search, so verify facts and recent news before publishing.
