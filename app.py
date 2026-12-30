import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from crew import generate_article

st.set_page_config(page_title="AI Article Writer", page_icon="📝", layout="centered")
st.title("📝 AI Article Writer")
st.caption("Three AI agents plan, write and edit your article.")

with st.form("brief"):
    topic = st.text_input("Topic", placeholder="e.g. AI in healthcare")
    audience = st.text_input("Target audience", "General tech-savvy readers")
    left, right = st.columns(2)
    length = left.selectbox("Length", ["Short (500-700 words)", "Medium (1000-1200 words)",
                                       "Long (1500-1800 words)"], index=1)
    tone = right.selectbox("Tone", ["Analytical", "Friendly", "Professional", "Persuasive"])
    language = st.radio("Language", ["English", "Arabic"], horizontal=True)
    keywords = st.text_input("SEO keywords (comma-separated)", "")
    cta = st.text_input("Call to action", "")
    submitted = st.form_submit_button("Write article", type="primary", use_container_width=True)

if submitted:
    if not topic.strip():
        st.warning("Enter a topic first.")
    else:
        try:
            with st.spinner("The agents are working. This can take a minute or two..."):
                article, plan = generate_article(
                    topic.strip(), audience, length, tone, keywords, cta, language)
            st.session_state.result = (article, plan)
        except Exception as error:
            print(error)  # details stay in the terminal
            if "429" in str(error):
                st.error("The free usage limit was reached. Wait a while and try again.")
            else:
                st.error("Could not write the article. Check the terminal for details.")

if "result" in st.session_state:
    article, plan = st.session_state.result
    article_tab, plan_tab = st.tabs(["Article", "Content plan"])
    article_tab.markdown(article)
    article_tab.download_button("Download article (.md)", article, "article.md")
    plan_tab.markdown(plan)
