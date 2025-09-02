import streamlit as st
from sentiment_llm import analyze_review

st.set_page_config(page_title="Movie Review Sentiment Analyzer", layout="wide")

def highlight_text(text, phrases):
    """Highlights the given phrases in the text."""
    if phrases:
        for phrase in phrases:
            text = text.replace(phrase, f"<mark>{phrase}</mark>")
    return text

st.title("🎬 Movie Review Sentiment Analyzer")
st.write("Enter a movie review below and click 'Analyze' to see the sentiment.")

# Text input
review_input = st.text_area("Movie Review", height=200, placeholder="e.g., 'This movie was fantastic! The acting was superb and the story was gripping.'")

# Analyze button
if st.button("Analyze"):
    if review_input.strip():
        with st.spinner('Analyzing...'):
            result = analyze_review(review_input)

        st.subheader("Analysis Result")

        if result and result.get("label") != "Error":
            label = result.get("label", "N/A")
            confidence = result.get("confidence", 0.0)
            explanation = result.get("explanation", "No explanation provided.")
            evidence = result.get("evidence_phrases", [])

            # Display label and confidence
            if label == "Positive":
                st.success(f"**Label:** {label}")
            elif label == "Negative":
                st.error(f"**Label:** {label}")
            else:
                st.info(f"**Label:** {label}")

            st.write(f"**Confidence:** {confidence:.2f}")
            st.write(f"**Explanation:** {explanation}")

            # Highlight evidence in the original text
            if evidence:
                st.subheader("Evidence in Text")
                highlighted_review = highlight_text(review_input, evidence)
                st.markdown(highlighted_review, unsafe_allow_html=True)
            else:
                st.write("No evidence phrases found.")
        else:
            st.error("Could not analyze the review. Please try again or check the logs.")
            st.write(result.get("explanation", "An unknown error occurred."))
    else:
        st.warning("Please enter a review to analyze.")
