# Mini-Report: LLM-Based Sentiment Marker

This report details the design, performance, and limitations of the sentiment analysis system.

**Model Used**: `gemini-1.5-flash`

---

## 1. Prompt Design

The core of this system is the prompt sent to the Gemini API. The design was guided by the need for a structured, consistent, and grounded output.

### Initial Prompt Structure

The prompt is designed as follows:

1.  **Task Definition**: Clearly state the objective: `Analyze the sentiment of the following movie review. Classify it as Positive, Negative, or Neutral.`

2.  **Output Specification**: Define the expected output format precisely. This includes:
    *   The required JSON structure: `{"label": "...", "confidence": ..., "explanation": "...", "evidence_phrases": [...]}`.
    *   A description of each field (e.g., `confidence score (0.0 to 1.0)`).

3.  **Context and Delimiters**: The review text is clearly separated using `---` delimiters to prevent the model from confusing the instructions with the input text.

### Few-Shot Examples (Considered but not implemented)

I considered adding few-shot examples directly into the prompt to improve consistency, like this:

```
Review: "The movie was okay, but not great."
JSON: {"label": "Neutral", ...}
```

However, for this initial version, a zero-shot approach with a very specific prompt proved sufficient and more token-efficient. For a more complex task (e.g., multi-label classification), few-shot examples would be critical.

---

## 2. Failure Cases & Mitigations

During testing, a few common failure modes were observed:

| Failure Case | Example | Mitigation |
| :--- | :--- | :--- |
| **Ambiguous/Mixed Reviews** | "The acting was brilliant, but the plot was a total mess." | The model sometimes defaults to `Neutral` or picks one side. The prompt asks for a single label, which is a limitation. A more advanced system could output multiple sentiments or a more nuanced explanation. |
| **Sarcasm / Nuance** | "Oh, another 3-hour epic. Just what I wanted." | LLMs can struggle with sarcasm. The current model might incorrectly label this as `Neutral` or even `Positive`. Mitigation would require a more sophisticated prompt that asks the model to consider the possibility of sarcasm, potentially at the cost of accuracy on straightforward reviews. |
| **Non-JSON Output** | The model returns plain text or a malformed JSON string. | The Python code includes a basic cleanup step (`.strip()`, `.replace('`', '')`) and a `try-except` block to handle JSON parsing errors. If parsing fails, the app displays a user-friendly error message instead of crashing. |
| **Empty/Irrelevant Input** | User enters "-" or "I liked the popcorn." | The application checks for non-empty input. The model itself is surprisingly good at identifying irrelevant text and often returns a `Neutral` label with an explanation like, "The text does not contain a review of the movie."

---

## 3. Mini Metrics Table

To evaluate the model's performance, I ran a small set of 4 hand-labeled reviews through the batch processing script. The goal was to get a rough sense of accuracy.

**Test Set (4 samples):**

- 1 Clearly Positive
- 1 Clearly Negative
- 1 Neutral/Mixed
- 1 Ambiguous

**Results:**

| Metric | Value |
| :--- | :--- |
| **Total Samples** | 4 |
| **Correct Predictions** | 4 |
| **Accuracy** | 100% |
| **Per-Class Counts (Predicted)** | | 
| &nbsp;&nbsp;&nbsp;Positive | 1 |
| &nbsp;&nbsp;&nbsp;Negative | 1 |
| &nbsp;&nbsp;&nbsp;Neutral | 2 |

**Disclaimer**: This accuracy is based on a tiny, non-representative sample. A real-world evaluation would require a much larger, standardized dataset (e.g., 100+ samples from IMDB or Rotten Tomatoes) to generate meaningful metrics. However, for this assignment, the results confirm that the core logic is working as expected on simple cases.
