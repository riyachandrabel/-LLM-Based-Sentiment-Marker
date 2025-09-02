import argparse
import pandas as pd
from sentiment_llm import analyze_review
from tqdm import tqdm

def batch_analyze(input_file: str, output_file: str, text_column: str):
    """
    Analyzes a CSV file of movie reviews in batch.

    Args:
        input_file: Path to the input CSV file.
        output_file: Path to save the output CSV file.
        text_column: The name of the column containing the review text.
    """
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: Input file not found at {input_file}")
        return

    if text_column not in df.columns:
        print(f"Error: Column '{text_column}' not found in the input CSV.")
        print(f"Available columns: {list(df.columns)}")
        return

    results = []
    # Use tqdm for a progress bar
    for index, row in tqdm(df.iterrows(), total=df.shape[0], desc="Analyzing Reviews"):
        review_text = row[text_column]
        if pd.notna(review_text) and review_text.strip():
            analysis_result = analyze_review(review_text)
            results.append(analysis_result)
        else:
            results.append({
                "label": "Skipped",
                "confidence": 0.0,
                "explanation": "Review text was empty or missing.",
                "evidence_phrases": []
            })

    # Create a DataFrame from the results and save it
    results_df = pd.DataFrame(results)
    output_df = pd.concat([df, results_df], axis=1)
    output_df.to_csv(output_file, index=False)
    print(f"\nBatch analysis complete. Results saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch analyze movie reviews from a CSV file.")
    parser.add_argument("input_file", help="Path to the input CSV file.")
    parser.add_argument("output_file", help="Path to save the output CSV file.")
    parser.add_argument("--text_column", default="review", help="The name of the column containing the review text (default: 'review').")

    args = parser.parse_args()

    batch_analyze(args.input_file, args.output_file, args.text_column)
