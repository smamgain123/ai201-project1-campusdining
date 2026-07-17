# The Unofficial Guide — Project 1

> **How to use this template:**
> Complete each section *after* you've built and tested the corresponding part of your system.
> Do not write placeholder text — if a section isn't done yet, leave it blank and come back.
> Every section below is required for submission. One-liners will not receive full credit.

---

## Domain

This project focuses on Rutgers University campus dining reviews. It helps students find practical information about dining halls, food quality, breakfast options, vegetarian choices, meal swipes, convenience, and overall student experiences.

This information is valuable because official Rutgers Dining pages provide menus, policies, and hours, but they do not show what students actually think about the food, wait times, value, or which locations are best for specific needs. The system combines student reviews and official dining information into a searchable RAG application.
---

## Document Sources

| # | Source | Type | URL or file path |
|---|--------|------|-----------------|
| 1 | Brower Commons Reviews | Reddit | documents/brower_commons.txt |
| 2 | Busch Dining Hall Reviews | Reddit | documents/busch_dining.txt |
| 3 | Livingston Dining Hall Reviews | Reddit | documents/livingston_dining.txt |
| 4 | Neilson Dining Hall Reviews | Reddit | documents/neilson_dining.txt |
| 5 | The Atrium Reviews | Reddit | documents/atrium_reviews.txt |
| 6 | Cafe West Reviews | Reddit | documents/cafe_west_reviews.txt |
| 7 | Best Rutgers Dining Discussions | Reddit | documents/reddit_best_dining.txt |
| 8 | Rutgers Breakfast Discussions | Reddit | documents/reddit_breakfast.txt |
| 9 | Rutgers Meal Swipes Discussions | Reddit | documents/reddit_meal_swipes.txt |
| 10 | Rutgers Dining FAQ | Official Rutgers Dining | documents/official_dining_faq.txt |

---

## Chunking Strategy

**Chunk size:** Approximately 350 characters

**Overlap:** 75 characters

**Why these choices fit your documents:**

The documents consist primarily of student reviews and Reddit discussions. A chunk size of approximately 350 characters keeps related opinions together while preventing chunks from becoming too large. A 75-character overlap helps preserve context when sentences span chunk boundaries and improves retrieval quality.

Before chunking, the documents were cleaned by removing extra whitespace and normalizing the text. The cleaned documents were then split into overlapping chunks for embedding.

**Final chunk count:**

51 chunks were generated across all 10 documents.
**Chunk size:**

**Overlap:**

**Why these choices fit your documents:**

**Final chunk count:**


---

## Embedding Model

**Model used:**

The project uses **sentence-transformers/all-MiniLM-L6-v2** to generate dense vector embeddings for each document chunk. This model was selected because it provides strong semantic similarity performance while remaining lightweight and fast enough to run locally.

**Production tradeoff reflection:**

If this system were deployed for production, I would evaluate larger embedding models such as OpenAI's text-embedding-3-large or multilingual embedding models. Larger models generally provide higher retrieval accuracy and better support for diverse queries, but they also increase latency, memory usage, and cost. Since this project focuses on English campus dining reviews, all-MiniLM-L6-v2 offers an effective balance between accuracy and efficiency.

---

## Retrieval Test Results

**Query 1:**

Which dining hall has the best breakfast?

Top returned chunks:
- busch_dining.txt chunk 2
- reddit_breakfast.txt chunk 2
- neilson_dining.txt chunk 2

Relevance explanation:

The retrieved chunks discuss breakfast quality, Busch's omelet station, and student opinions about breakfast, making them relevant to the user's question.

---

**Query 2:**

What do students say about The Atrium?

Top returned chunks:
- atrium_reviews.txt chunk 6
- atrium_reviews.txt chunk 5
- atrium_reviews.txt chunk 0

Relevance explanation:

The retrieved chunks contain multiple student opinions describing The Atrium's food quality, pricing, customization, and overall experience.

---

**Query 3:**

Which place is better for vegetarian food?

Top returned chunks:
- reddit_best_dining.txt chunk 5
- atrium_reviews.txt chunk 4
- reddit_best_dining.txt chunk 0

Relevance explanation:

These chunks mention Harvest as the preferred location for vegetarian students and compare it with other dining locations.
---

**Query 3:**

Top returned chunks:
-
-
-

Relevance explanation:

---

## Grounded Generation

**System prompt grounding instruction:**

The language model is instructed to answer **only using the retrieved document chunks**. If the retrieved context does not contain enough information to answer the question, it is instructed to respond:

> "I don't have enough information in the provided documents to answer that."

This prevents the model from relying on outside knowledge or hallucinating information.

**How source attribution is surfaced in the response:**

After retrieval, the top five most relevant chunks are passed to the language model as context. The application also returns the filename and chunk ID for every retrieved chunk. These sources are displayed beneath the generated answer in the Gradio interface so users can verify where the information came from.
---
## Example Responses

### Grounded response 1

**Query:**

Which dining hall has the best breakfast?

**Response:**

According to the retrieved reviews, Busch Dining Hall is the strongest breakfast recommendation because several students specifically praised the omelet station and breakfast options. While the documents do not explicitly rank every dining hall, Busch received the most positive breakfast-related comments.

**Source attribution:**

- busch_dining.txt chunk 2
- reddit_breakfast.txt chunk 2
- neilson_dining.txt chunk 2

---

### Grounded response 2

**Query:**

Which place is better for vegetarian food?

**Response:**

The retrieved reviews recommend Harvest as the preferred dining location for vegetarian students. One reviewer specifically mentioned switching from The Atrium to Harvest because it offers better vegetarian options.

**Source attribution:**

- reddit_best_dining.txt chunk 5
- atrium_reviews.txt chunk 4
- reddit_best_dining.txt chunk 0

---

### Out-of-scope query

**Query:**

What is the healthiest low-sodium meal at Rutgers dining halls?

**System response (refusal):**

I don't have enough information in the provided documents to answer that.

---
## Query Interface

**Input fields:**

- A single text box where the user enters a natural language question about Rutgers campus dining.

**Output format:**

The interface displays:
1. A generated answer based only on the retrieved documents.
2. A list of source documents (filename and chunk information) used to generate the response.

---

### Sample Interaction Transcript

> **User:** Which dining hall has the best breakfast?

> **System:** According to the retrieved reviews, Busch Dining Hall is the strongest breakfast recommendation because several students specifically praised the omelet station and breakfast options. While the documents do not explicitly rank every dining hall, Busch received the most positive breakfast-related comments.

> **Sources:**
> - busch_dining.txt chunk 2
> - reddit_breakfast.txt chunk 2
> - neilson_dining.txt chunk 2


---

# AI Usage Transparency

AI tools were used to assist with development and documentation throughout this project.

Specifically, AI assistance was used to:

- Debug Python errors related to ChromaDB, Groq API integration, virtual environments, and dependency conflicts.
- Improve the project documentation by organizing the README, evaluation report, and planning document according to the project requirements.
- Explain implementation concepts and provide guidance while writing the RAG pipeline.

All code was reviewed, tested, modified as needed, and integrated by the project author before submission.

---

**Sample Interaction Transcript**

<!-- Show a complete query → response exchange as it actually appears in your interface.
     Must be text — not a screenshot. -->

> **User:** 

> **System:** 

---

## Evaluation Report
## Evaluation

### Test Question 1

**Question:** Which dining hall has the best breakfast?

**Expected:** Busch Dining Hall should be recommended because multiple reviews praise the omelet station and breakfast.

**Actual:** The system identified Busch Dining Hall as the likely best breakfast option while noting that the evidence was based on positive mentions of the omelet station.

**Result:** ✅ Correct

---

### Test Question 2

**Question:** What do students say about The Atrium?

**Expected:** Students generally consider The Atrium expensive, with limited customization and mixed food quality.

**Actual:** The system summarized that students found The Atrium expensive, lacking customization, and generally inferior to other dining options.

**Result:** ✅ Correct

---

### Test Question 3

**Question:** Which place is better for vegetarian food?

**Expected:** Harvest should be recommended because multiple reviews mention better vegetarian options.

**Actual:** The system correctly identified Harvest as the preferred vegetarian dining option.

**Result:** ✅ Correct

---

### Test Question 4

**Question:** Which dining hall do students say is convenient?

**Expected:** Busch Dining Hall should be identified because students mention its convenience.

**Actual:** The system correctly returned Busch Dining Hall as the convenient option.

**Result:** ✅ Correct

---

### Test Question 5 (Failure Case)

**Question:** What is the healthiest low-sodium meal at Rutgers dining halls?

**Expected:** The system should indicate insufficient information.

**Actual:** The system responded that it did not have enough information in the provided documents.

**Result:** ✅ Correct behavior

---

### Observations

- The system successfully answered questions grounded in the collected review documents.
- Source attribution was provided for every answer.
- Retrieval occasionally returned chunks from unrelated documents (for example, Atrium reviews when answering breakfast questions), suggesting that document chunking and document quality could be improved.
- Overall, the system performed well for opinion-based dining questions while correctly refusing questions outside the available knowledge base.

----

---

# Reflection

This project demonstrated how Retrieval-Augmented Generation (RAG) can improve the reliability of LLM responses by grounding answers in retrieved documents instead of relying on the model's internal knowledge. During development, I found that retrieval quality depends heavily on document quality and chunking strategy. Some retrieval results occasionally included partially relevant chunks because Reddit discussions often contained multiple topics within the same post.

If I were to continue improving this project, I would:
- Collect more diverse and higher-quality documents.
- Experiment with sentence-based chunking instead of character-based chunking.
- Add metadata filtering (for example, filtering by dining hall).
- Experiment with hybrid retrieval (keyword + vector search).
- Improve retrieval ranking using a reranker model before passing context to the LLM.

Overall, the system successfully answered opinion-based campus dining questions, provided source attribution, and correctly refused to answer questions that were not supported by the available documents.