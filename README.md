# LLM-Based Sentiment Marker for Movie Reviews

This project is a simple Streamlit application that uses the Gemini LLM to classify movie reviews as Positive, Negative, or Neutral. It provides a confidence score, a brief explanation, and highlights evidence phrases in the text.

## Features

- **Sentiment Analysis**: Classifies reviews into Positive, Negative, or Neutral.
- **LLM-Powered**: Uses Google's Gemini Pro for analysis.
- **Interactive UI**: A simple Streamlit web interface for single-review analysis.
- **Evidence Highlighting**: Shows which parts of the review influenced the sentiment.
- **Batch Processing**: Includes a script to analyze a CSV of reviews.

## Project Structure

```
.gitignore
README.md
REPORT.md
requirements.txt
sentiment_llm.py
streamlit_app.py
batch_eval.py
```

- `streamlit_app.py`: The main file for the Streamlit web application.
- `sentiment_llm.py`: Contains the core logic for interacting with the Gemini API.
- `batch_eval.py`: A command-line script for batch processing reviews from a CSV.
- `requirements.txt`: A list of Python dependencies for the project.
- `README.md`: This file, containing setup and usage instructions.
- `REPORT.md`: A brief report on the project, including prompt design and metrics.

## Setup and Installation

1.  **Clone the repository** (or download the files).

2.  **Create and activate a virtual environment** (recommended):

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your API Key**:

    Create a file named `.env` in the root of the project directory and add your Gemini API key:

    ```
    GEMINI_API_KEY="YOUR_API_KEY_HERE"
    ```

    *Note: The `.env` file is included in `.gitignore` to prevent accidentally committing your API key.*

## How to Run

### 1. Interactive Streamlit App

To start the web application, run the following command in your terminal:

```bash
streamlit run streamlit_app.py
```

This will open the application in your web browser.

### 2. Batch Processing Script

To analyze a CSV file of reviews, use the `batch_eval.py` script. You'll need a CSV file with a column containing the review text.

```bash
python3 batch_eval.py <input_csv_path> <output_csv_path> --text_column <name_of_review_column>
```

**Example:**

If you have a file named `reviews.csv` with a column named `review_text`, you can run:

```bash
python3 batch_eval.py reviews.csv results.csv --text_column review_text
```

This will generate a `results.csv` file with the original data plus the analysis results.
