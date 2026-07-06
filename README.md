# The Unofficial Guide — Project 1

> **How to use this template:**
> Complete each section *after* you've built and tested the corresponding part of your system.
> Do not write placeholder text — if a section isn't done yet, leave it blank and come back.
> Every section below is required for submission. One-liners will not receive full credit.

---

## Domain

<!-- What topic or category of knowledge does your system cover?
     Why is this knowledge valuable, and why is it hard to find through official channels?
     Example: "Student reviews of CS professors at [university] — useful because official
     course descriptions don't reflect teaching style, exam difficulty, or workload." -->

---

## Document Sources

<!-- List every source you collected documents from.
     Be specific: include URLs, subreddit names, forum thread titles, or file names.
     Aim for variety — sources that together cover different subtopics or perspectives. -->

| # | Source | Type | URL or file path |
|---|--------|------|-----------------|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |

---

## Chunking Strategy

<!-- Describe your chunking approach with enough specificity that someone else could reproduce it.
     Include:
     - Chunk size (characters or tokens) and why that size fits your documents
     - Overlap size and why (or why not) you used overlap
     - Any preprocessing you did before chunking (e.g., stripping HTML, removing headers)
     - What your final chunk count was across all documents -->

**Chunk size:**

**Overlap:**

**Why these choices fit your documents:**

**Final chunk count:**

---

## Sample Chunks

<!-- Paste 5 representative chunks from your document collection after running your ingestion pipeline.
     For each chunk, note which source document it came from.
     These must be actual text — not screenshots. -->

| # | Source document | Chunk text |
|---|----------------|------------|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

---

## Embedding Model

<!-- Name the embedding model you used and explain your choice.
     Then answer: if you were deploying this system for real users and cost wasn't a constraint,
     what tradeoffs would you weigh in choosing a different model?
     Consider: context length limits, multilingual support, accuracy on domain-specific text,
     latency, and local vs. API-hosted. -->

**Model used:**

**Production tradeoff reflection:**

---

## Retrieval Test Results

<!-- Run these 3 queries through your retrieval system and record the top returned chunks.
     For at least 2 of the 3, explain why the returned chunks are relevant to the query.
     Results must be text — not screenshots. -->

**Query 1:**

Top returned chunks:
-
-
-

Relevance explanation:

---

**Query 2:**

Top returned chunks:
-
-
-

Relevance explanation:

---

**Query 3:**

Top returned chunks:
-
-
-

Relevance explanation:

---

## Grounded Generation

<!-- Explain how your system enforces grounding — how does it prevent the LLM from answering
     beyond the retrieved documents?
     Describe both your system prompt (what instruction you gave the model) and any structural
     choices (e.g., how you formatted the context, whether you filtered low-relevance chunks).
     Do not just say "I told it to use the documents" — show the actual instruction or explain
     the mechanism. -->

**System prompt grounding instruction:**

**How source attribution is surfaced in the response:**

---

## Example Responses

<!-- Provide at least 2 grounded responses (query + response + source attribution)
     and 1 out-of-scope query showing your system's refusal.
     All entries must be text — not screenshots. -->

**Grounded response 1**

Query:

Response:

Source attribution:

---

**Grounded response 2**

Query:

Response:

Source attribution:

---

**Out-of-scope query**

Query:

System response (refusal):

---

## Query Interface

<!-- Describe your query interface: what are the input fields, what does the output look like?
     Then provide a complete sample interaction transcript showing a real exchange. -->

**Input fields:**

**Output format:**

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