import chromadb
from sentence_transformers import SentenceTransformer

from ingest import load_documents

CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "campus_dining_reviews"

model = SentenceTransformer("all-MiniLM-L6-v2")


def build_vector_store():
    chunks = load_documents()

    client = chromadb.PersistentClient(path=CHROMA_DIR)

    # Reset collection so reruns use fresh chunks
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(name=COLLECTION_NAME)

    texts = [chunk["text"] for chunk in chunks]
    embeddings = model.encode(texts).tolist()

    ids = [f'{chunk["source"]}_{chunk["chunk_id"]}' for chunk in chunks]
    metadatas = [
        {
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
        }
        for chunk in chunks
    ]

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"Added {len(chunks)} chunks to ChromaDB")


def retrieve(query, top_k=5):
    client = chromadb.PersistentClient(path=CHROMA_DIR)
    collection = client.get_collection(name=COLLECTION_NAME)

    query_embedding = model.encode([query]).tolist()[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )

    retrieved = []

    for doc, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        retrieved.append(
            {
                "text": doc,
                "source": metadata["source"],
                "chunk_id": metadata["chunk_id"],
                "distance": distance,
            }
        )

    return retrieved


if __name__ == "__main__":
    build_vector_store()

    test_query = "Which dining hall has the best breakfast?"
    results = retrieve(test_query)

    print("\nQuery:", test_query)

    for result in results:
        print("=" * 80)
        print(f'Source: {result["source"]} | Chunk: {result["chunk_id"]} | Distance: {result["distance"]:.4f}')
        print(result["text"])