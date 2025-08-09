# OpenAI API integration
import openai

def generate_wikipedia_article(text: str, api_key: str) -> str:
    openai.api_key = api_key
    prompt = (
        "Write a detailed Wikipedia-style article based on the following information. "
        "Include sections, headings, and a neutral tone.\n\n{text}"
    )
    response = openai.OpenAI(api_key=api_key).chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
