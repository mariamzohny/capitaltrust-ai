from functools import lru_cache
from pathlib import Path
import os

from dotenv import load_dotenv
from langfuse import get_client

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


load_dotenv(
    Path(__file__).resolve().parents[2] / ".env"
)




BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "cbe_monetary_policy_guidelines.md"
DB_PATH = BASE_DIR / "chroma_db"


@lru_cache(maxsize=1)
def build_vector_database():
    print("Loading ChromaDB...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"}
    )

    vectorstore = Chroma(
        collection_name="cbe_guidelines",
        embedding_function=embeddings,
        persist_directory=str(DB_PATH)
    )

    # Reuse documents already stored in ChromaDB
    existing = vectorstore.get(limit=1)

    if existing["ids"]:
        print("Using existing ChromaDB.")
        return vectorstore

    # Build the database only when empty
    loader = TextLoader(
        str(DATA_PATH),
        encoding="utf-8"
    )

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    vectorstore.add_documents(chunks)

    print(f"Stored {len(chunks)} chunks.")

    return vectorstore

 

def search_with_tracing(vectorstore, query, k=5):
    langfuse = get_client()

    with langfuse.start_as_current_observation(
        name="CBE_RAG_Retrieval",
        as_type="retriever",
        input={"query": query, "k": k}
    ) as span:

        results = vectorstore.similarity_search(query, k=k)

        span.update(
            output={
                "retrieved_chunks": len(results),
                "sources": [
                    doc.metadata.get("source", "unknown")
                    for doc in results
                ]
            }
        )

        print("RAG retrieval completed.")
        print("Retrieved chunks:", len(results))
    

    langfuse.flush()
    return results





if __name__ == "__main__":
    vectorstore = build_vector_database()

    query = (
        "SECTION 1 Current Corridor Rates "
        "Overnight Deposit Rate Overnight Lending Rate"
    )

    results = search_with_tracing(
        vectorstore=vectorstore,
        query=query,
        k=5
    )

    for i, doc in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print(doc.page_content)

