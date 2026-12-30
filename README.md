<div align="center">

# 📝 AI Article Writer

### Three AI agents. One brief. A ready-to-edit article.

![Python](https://img.shields.io/badge/Python-3.10--3.13-3776AB?logo=python&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-FF5A50)
![Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?logo=googlegemini&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)

</div>

---

<img width="1844" height="716" alt="Screenshot 2026-12-30 111107" src="https://github.com/user-attachments/assets/8ac9639a-5b0d-4f76-8849-358fe5b5866f" />
<img width="727" height="855" alt="Screenshot 2026-12-30 111217" src="https://github.com/user-attachments/assets/baf11143-49a1-4cb7-ab2d-f8a7b09433cd" />

## 💡 The Idea

Writing a good article takes more than one step: you **plan**, you **write**, then you **edit**.
This project gives each step to its own AI agent. You fill in a short brief, and the crew turns it into a structured blog post.

## 🤖 Meet the Crew

```mermaid
flowchart LR
    U([👤 Your brief]) --> P[🧭 Planner]
    P -->|content plan| W[✍️ Writer]
    W -->|draft| E[🔍 Editor]
    E --> A([📄 Final article])
```

| Agent | Job |
|---|---|
| 🧭 **Content Planner** | Analyzes the audience and builds the outline and SEO plan |
| ✍️ **Content Writer** | Turns the plan into a full article |
| 🔍 **Editor** | Proofreads, balances viewpoints and polishes the final text |

## ✨ Features

- 🎯 **Custom brief:** topic, audience, SEO keywords and call to action
- 📏 **Three lengths:** short, medium or long
- 🎭 **Four tones:** analytical, friendly, professional or persuasive
- 🌍 **Two languages:** English and Arabic
- 🗺️ **Transparent process:** view the Planner's content plan in its own tab
- ⬇️ **One-click download** as Markdown
- 🔐 **Safe setup:** the API key stays in `.env`, never in the interface

## 🚀 Quick Start

**1. Open the project folder** and create a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS / Linux: source .venv/bin/activate
```

**2. Install the dependencies:**

```bash
pip install -r requirements.txt
```

**3. Add your API key.** Get one from [Google AI Studio](https://aistudio.google.com/apikey), then:

```bash
copy .env.example .env          # macOS / Linux: cp .env.example .env
```

```env
GEMINI_API_KEY=your_key_here
MODEL=gemini/gemini-3.5-flash-lite
```

**4. Run the app:**

```bash
streamlit run app.py
```

## 🖱️ How to Use

1. Enter a **topic**, for example *AI in healthcare*.
2. Choose the **audience, length, tone and language**.
3. Optionally add **keywords** and a **call to action**.
4. Click **Write article** and give the agents a minute or two.
5. Read the **Article** tab, check the **Content plan** tab, and download the result.

## 🗂️ Project Structure

```text
article-writer/
├── app.py              # Streamlit interface
├── crew.py             # Agents, tasks and crew
├── requirements.txt    # Dependencies
├── .env.example        # Settings template
├── .gitignore
└── README.md
```

## ⚠️ Limitations

- The agents have **no web search**, so they may miss recent news or get facts wrong.
- Always review an article before publishing it.
- Free API usage has rate limits.

---

<div align="center">

Built by **Zyad Ramadan** · ⭐ Star the repo if you like it

</div>
