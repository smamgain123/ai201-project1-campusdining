import os
from dotenv import load_dotenv
from groq import Groq
from query import retrieve

loaded = load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask(question):
    retrieved_chunks = retrieve(question, top_k=5)

    context_parts = []
    sources = []

    for chunk in retrieved_chunks:
        source_label = f'{chunk["source"]} chunk {chunk["chunk_id"]}'
        sources.append(source_label)

        context_parts.append(
            f'Source: {source_label}\n'
            f'Text: {chunk["text"]}'
        )

    context = "\n\n---\n\n".join(context_parts)

    prompt = f"""
You are answering questions about Rutgers campus dining reviews.

Use ONLY the context below.
If the context does not contain enough information, say:
"I don't have enough information in the provided documents to answer that."

Question:
{question}

Context:
{context}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a grounded RAG assistant. Do not use outside knowledge."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": sources,
        "retrieved_chunks": retrieved_chunks
    }


if __name__ == "__main__":
    result = ask("Which dining hall has the best breakfast?")

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print("-", source)