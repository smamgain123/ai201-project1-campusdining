# Project 1 Planning: The Unofficial Guide

## Domain


This project focuses on Rutgers University campus dining reviews. The goal is to help students quickly find useful information about dining halls, food quality, breakfast options, vegetarian meals, wait times, meal plans, and overall dining experiences. Official Rutgers Dining resources provide menus and hours, but they do not capture student opinions and experiences. A Retrieval-Augmented Generation (RAG) system makes this information searchable using natural language questions.

## Documents

The knowledge base consists of 10 text documents collected from public sources.

Documents include:

- Brower Commons reviews
- Busch Dining Hall reviews
- Livingston Dining Hall reviews
- Neilson Dining Hall reviews
- The Atrium reviews
- Cafe West reviews
- Reddit discussions about the best dining locations
- Reddit discussions about breakfast
- Reddit discussions about meal swipes
- Official Rutgers Dining FAQ

These documents contain student opinions, recommendations, dining experiences, and official Rutgers dining information.

## Architecture

                 User Question
                       │
                       ▼
              Document Retrieval
                       │
                       ▼
             Sentence Embeddings
        (all-MiniLM-L6-v2)
                       │
                       ▼
                 ChromaDB
               Vector Database
                       │
                       ▼
            Top-5 Relevant Chunks
                       │
                       ▼
         Groq Llama-3.3-70B-Versatile
                       │
                       ▼
        Final Answer + Source Documents
## Chunking Strategy

The documents are cleaned and divided into chunks of approximately 350 characters with a 75-character overlap. This chunk size preserves enough context for semantic search while preventing chunks from becoming too large. Overlapping text helps maintain context between neighboring chunks.


## Embedding Model

The project uses the sentence-transformers/all-MiniLM-L6-v2 embedding model. This model produces dense semantic embeddings that capture the meaning of each document chunk and enables efficient similarity search within the vector database.

## Vector Database

ChromaDB is used as the vector database. Each chunk is stored together with its embedding and metadata, including the source filename and chunk ID. When a user submits a question, the system retrieves the five most semantically similar chunks before generating an answer.

## Language Model

The application uses Groq's Llama-3.3-70B-Versatile model for answer generation. Retrieved document chunks are provided as context, and the model is instructed to answer only using the retrieved information. If the required information is not available, the model responds that there is insufficient information in the documents.

## Retrieval Strategy

For each user query, the question is embedded using the same embedding model as the documents. ChromaDB performs semantic similarity search and returns the top five most relevant chunks. These retrieved chunks are then passed to the language model to generate the final answer together with source attribution.

## Evaluation

Five representative questions were tested.

Successful Questions:
- Which dining hall has the best breakfast?
- What do students say about The Atrium?
- Which place is better for vegetarian food?
- Which dining hall is considered the most convenient?

Failure Case:
- What is the healthiest low-sodium meal at Rutgers dining halls?

The system correctly answered the first four questions using the retrieved documents. For the final question, the system appropriately responded that insufficient information was available in the document collection.

## Reflection

The RAG pipeline successfully retrieves relevant dining reviews and generates grounded responses with source attribution. One limitation observed during testing is that some retrieved chunks are only partially relevant because several source documents contain multiple topics within the same text. Improving document quality, organizing reviews by topic, and experimenting with different chunking strategies would likely improve retrieval accuracy. Overall, the system performs well for opinion-based campus dining questions while correctly refusing to answer questions outside the available knowledge base.

