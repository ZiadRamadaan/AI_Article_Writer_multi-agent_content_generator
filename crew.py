"""Three agents: Planner -> Writer -> Editor. No UI code here."""
import os

os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

from crewai import LLM, Agent, Crew, Task

DEFAULT_MODEL = "gemini/gemini-3.5-flash-lite"


def generate_article(topic, audience, length, tone, keywords, cta, language):
    """Return (article_markdown, content_plan)."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to the .env file.")

    llm = LLM(model=os.getenv("MODEL", DEFAULT_MODEL), api_key=api_key)

    def agent(role, goal, backstory):
        return Agent(role=role, goal=goal, backstory=backstory, llm=llm,
                     allow_delegation=False, verbose=True)

    planner = agent(
        "Content Planner",
        "Plan engaging and factually accurate content on {topic}",
        "You plan blog articles that help the audience learn and make informed "
        "decisions. Your plan is the basis for the Content Writer.",
    )
    writer = agent(
        "Content Writer",
        "Write an insightful and factually accurate article about {topic}",
        "You follow the planner's outline, give balanced insights, and make clear "
        "when a statement is an opinion rather than a fact.",
    )
    editor = agent(
        "Editor",
        "Polish the article so it is clear, accurate and ready to publish",
        "You follow journalistic best practices, keep viewpoints balanced and "
        "remove unsupported claims.",
    )

    plan = Task(
        description=(
            "Create a content plan on {topic} for this audience: {audience}. "
            "Include key points, key players, an outline, these SEO keywords: "
            "{keywords}, and this call to action: {cta}. "
            "Do not invent statistics, quotes or sources."
        ),
        expected_output="A content plan with audience analysis, outline and SEO keywords.",
        agent=planner,
    )
    write = Task(
        description=(
            "Using the plan, write a blog post on {topic} in {language}. "
            "Tone: {tone}. Length: {length}. Use the keywords {keywords} naturally. "
            "Include an introduction, titled sections and a conclusion ending with "
            "this call to action: {cta}"
        ),
        expected_output="A complete blog post in Markdown.",
        agent=writer,
    )
    edit = Task(
        description=(
            "Proofread and improve the blog post. Keep it in {language}, "
            "with a {tone} tone and a length of {length}."
        ),
        expected_output="Only the final article in Markdown, without comments or code fences.",
        agent=editor,
    )

    crew = Crew(agents=[planner, writer, editor], tasks=[plan, write, edit], verbose=True)
    result = crew.kickoff(inputs={
        "topic": topic, "audience": audience, "length": length, "tone": tone,
        "keywords": keywords or "choose suitable ones",
        "cta": cta or "invite the reader to share their opinion",
        "language": language,
    })
    return result.raw, result.tasks_output[0].raw
