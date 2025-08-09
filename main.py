from agents.data_extractor import extract_data
from agents.summarizer     import summarize_text
from agents.page_formatter import format_as_wiki
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def main():
    source = input("Enter URL or file path: ")
    title  = input("Enter page title: ")

    # 1. Extract raw text
    raw = extract_data(source)

    # 2. If long, split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    if isinstance(raw, str) and len(raw) > 1000:
        chunks = splitter.split_text(raw)
    else:
        chunks = [raw] if isinstance(raw, str) else raw

    # 3. Summarize each chunk
    summaries = []
    for idx, chunk in enumerate(chunks, 1):
        print(f"Summarizing chunk {idx}/{len(chunks)}…")
        summaries.append(summarize_text(chunk, OPENAI_API_KEY))
    full_summary = "\n\n".join(summaries)

    # 4. Format and write the wiki page
    wiki_md = format_as_wiki(title, full_summary)
    out_path = os.path.join("outputs", "generated_page.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(wiki_md)

    print(f"✅ Saved to {out_path}")

if __name__ == "__main__":
    main()
