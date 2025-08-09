import os
from llama_index import SimpleDirectoryReader, GPTVectorStoreIndex

def build_index(source_dir: str, index_path: str = "wiki_index.json"):
    # 1. Read all files in the directory
    documents = SimpleDirectoryReader(source_dir).load_data()

    # 2. Build a vector-store index
    index = GPTVectorStoreIndex.from_documents(documents)

    # 3. Persist the index to disk
    index.save_to_disk(index_path)
    print(f"Index saved to {index_path}")

def query_index(index_path: str, query_str: str):
    # 4. Load the index back from disk
    index = GPTVectorStoreIndex.load_from_disk(index_path)

    # 5. Create a query engine and ask your question
    query_engine = index.as_query_engine()
    response = query_engine.query(query_str)
    return response

if __name__ == "__main__":
    # Build once:
    build_index("wikipedia_sources")

    # Then query:
    answer = query_index("wiki_index.json", "Give me an overview of OpenAI")
    print("📖", answer)
