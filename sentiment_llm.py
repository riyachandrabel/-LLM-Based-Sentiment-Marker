import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API
try:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")
    genai.configure(api_key=api_key)
except ValueError as e:
    print(f"Error: {e}")
    # You might want to exit or handle this more gracefully in a real app

# Create the model
model = genai.GenerativeModel('gemini-1.5-flash')

def analyze_review(review_text: str) -> dict:
    """
    Analyzes a movie review using the Gemini LLM to determine sentiment.

    Args:
        review_text: The text of the movie review.

    Returns:
        A dictionary containing the sentiment label, confidence, explanation,
        and evidence phrases.
    """
    prompt = f"""Analyze the sentiment of the following movie review. Classify it as Positive, Negative, or Neutral.
Provide a confidence score (0.0 to 1.0), a brief explanation for your classification, and a list of 2-3 phrases from the text that support your analysis.

Return the output as a compact JSON object with the following keys: "label", "confidence", "explanation", "evidence_phrases".

Review:
---
{review_text}
---

JSON Output:
"""

    try:
        response = model.generate_content(prompt)
        
        # Debugging: Print the raw response text
        # print("Raw response from API:", response.text)

        # Clean the response to extract only the JSON part
        json_str = response.text.strip().replace('`', '')
        if json_str.startswith('json'):
            json_str = json_str[4:].strip()

        # Parse the JSON string
        result = json.loads(json_str)
        return result

    except Exception as e:
        print(f"An error occurred: {e}")
        return {
            "label": "Error",
            "confidence": 0.0,
            "explanation": "Failed to analyze the review due to an API or parsing error.",
            "evidence_phrases": []
        }

# Example usage (for testing)
if __name__ == '__main__':
    test_review_positive = "This movie was an absolute masterpiece! The acting was superb, the plot was gripping, and the cinematography was breathtaking. I was on the edge of my seat the entire time. A must-see!"
    test_review_negative = "What a waste of time. The plot was predictable, the characters were one-dimensional, and the dialogue was cringeworthy. I wouldn't recommend this to my worst enemy."
    test_review_neutral = "The film had some interesting concepts and decent visual effects, but the story failed to leave a lasting impact. It's a decent way to pass the time, but not particularly memorable."

    print("--- Testing Positive Review ---")
    print(analyze_review(test_review_positive))

    print("\n--- Testing Negative Review ---")
    print(analyze_review(test_review_negative))

    print("\n--- Testing Neutral Review ---")
    print(analyze_review(test_review_neutral))
