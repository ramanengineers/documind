# DocuMind – Intelligent Document Analyzer

DocuMind is a Python command-line application that analyzes text documents and extracts useful information through text-processing techniques.

## Features

- Load and read text documents.
- Count words, sentences, and paragraphs.
- Extract the top five keywords.
- Search for words and phrases within documents.
- Generate extractive summaries using word-frequency scoring.
- Interactive menu for document operations.
- Handle common file-reading errors.
- Automated tests using pytest.

## Technologies

- Python 3
- Regular Expressions (re)
- Collections (Counter)
- Pytest

## Installation

Clone the repository:

    git clone https://github.com/ramanengineers/documind.git
    cd documind

Install dependencies:

    pip install -r requirements.txt

## Run the Application

    python project.py

Enter the sample document path when prompted:

    documents/sample.txt

## Run Tests

    pytest -v

## How Summarization Works

DocuMind uses frequency-based extractive summarization:

1. Calculate the frequency of meaningful words.
2. Score sentences based on their word frequencies.
3. Select the highest-scoring sentences.
4. Restore their original document order.

## Current Limitations

- Supports plain-text (.txt) documents.
- Sentence detection is punctuation-based.
- Keyword extraction uses a predefined English stop-word list.
- Summarization is frequency-based, not semantic or AI-generated.

## Future Enhancements

- PDF document support.
- Multiple document analysis.
- Structured analysis reports.
- AI-powered summarization.
- Semantic search and Retrieval-Augmented Generation (RAG).

## Author

Raman
