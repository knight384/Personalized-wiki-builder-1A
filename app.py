import streamlit as st
import openai
import os
from dotenv import load_dotenv


# --- Wikipedia Article Generator ---
def generate_wikipedia_article(topic: str, api_key: str) -> str:
    client = openai.OpenAI(api_key=api_key)
    prompt = (
        f"You are a professional Wikipedia editor. Your task is to write a detailed Wikipedia article ONLY about the topic: '{topic}'. "
        "Do NOT mention or discuss any other topic. Ignore any unrelated information. "
        "Structure the article with sections such as Introduction, History, Principles, Applications, Notable Figures, and References if relevant. "
        "Use a neutral, factual tone and follow Wikipedia's style. "
        "If you do not know the answer, say 'No information available.'"
    )
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating article: {e}"


# --- Streamlit UI ---
st.set_page_config(page_title="Wikipedia Builder", layout="wide")
st.sidebar.header("📑 Table of Contents")
st.sidebar.caption("Generate an article to see contents")
if "toc" not in st.session_state:
    st.session_state["toc"] = []
if st.session_state["toc"]:
    for i, entry in enumerate(st.session_state["toc"], 1):
        st.sidebar.markdown(f"**{i}. {entry['topic']}**")

st.markdown("<h1 style='text-align: center;'>📚 Wikipedia Builder 📚</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Generate detailed Wikipedia-style articles using AI agents</p>", unsafe_allow_html=True)

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")  # Set your key in .env, never commit the real key

topic = st.text_input("Enter topic:", placeholder="e.g., Ancient Rome, Quantum Physics...")
generate_btn = st.button("✍️ Generate", use_container_width=True)

if generate_btn:
    if not topic:
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating Wikipedia article..."):
            article = generate_wikipedia_article(topic, openai_api_key)
            if article.strip().lower().startswith("error generating article"):
                st.error(article)
            else:
                st.success(f"Wikipedia Article for '{topic}'")
                st.write(article)
                st.session_state["toc"].append({"topic": topic, "article": article})
