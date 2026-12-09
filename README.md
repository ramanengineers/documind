# DocuMind – Intelligent Document Analyzer

#### Video Demo: https://youtu.be/4PnGNHSNQTU

## About the Project

DocuMind is a Python command-line application I built as my CS50P final project. The idea behind it was to create something practical where I could apply what I learned throughout the course.

When working with a text document, sometimes you just want to get a quick idea of what's inside without reading the entire thing. DocuMind helps with that by showing basic document statistics, finding frequently used words, searching for specific content, and generating a short summary. I haven't used any AI service, so DocuMind runs offline and its output is predictable and easy to test. I used regular expressions for sentence splitting; they are simple but can misread abbreviations.

The application has a simple menu that lets users choose what they want to do. They can load a document, analyze it, search through it, view a summary, or load another document.

## What It Can Do

**Document Analysis**

Once a document is loaded, DocuMind displays the total number of words, sentences, and paragraphs. This gives users a quick overview of the document.

**Keyword Extraction**

The application finds the five most frequently used meaningful words in the document. Before counting them, it converts words to lowercase and filters out common English words such as "the", "is", and "and". I used Python's `Counter` to keep track of word frequencies.

**Search**

Users can search for a particular word or phrase. The search is case-insensitive, so it doesn't matter whether the user enters uppercase or lowercase letters. Matching sentences are displayed as results.

**Text Summarization**

This was one of the more interesting parts of the project. Instead of using an external AI service, I implemented a simple frequency-based approach.

The application first calculates how often meaningful words appear in the document. It then uses those frequencies to score individual sentences. Sentences with higher scores are considered more important and selected for the summary. Finally, the selected sentences are displayed in their original order.

**Error Handling**

I also added handling for common file-related problems, such as an incorrect file path, missing files, permission issues, and attempts to open directories. The application displays an appropriate message instead of unexpectedly crashing.

## Project Files

- `project.py` – Contains the main application and all the functions used for document loading, analysis, searching, summarization, and menu handling.
- `test_project.py` – Contains automated tests to check that the different functions work as expected, including some edge cases.
- `documents/sample.txt` – A sample document to try out the application.
- `documents/sample2.txt` – Another sample document to try out the application.
- `requirements.txt` – Lists the dependency needed to run the tests.
- `.gitignore` – Keeps unnecessary files, such as Python cache and virtual environment folders, out of Git.

## How I Built It

I used Python 3 and mostly relied on its built-in libraries. The `re` module handles text matching and sentence splitting, while `Counter` from `collections` is used for calculating word frequencies.

I decided to keep the application command-line based so I could focus on the actual Python logic rather than spending time building a user interface.

I also separated the functionality into smaller functions instead of putting everything inside one large block of code. This made the application easier to test, understand, and maintain.

For testing, I used pytest. The test suite covers normal scenarios as well as edge cases such as empty input, duplicate sentences, and file-reading errors.

## How to Run It

Clone the repository:

```bash
git clone https://github.com/ramanengineers/documind.git
```

Switch to directory:

```bash
cd documind
```

Install the dependency:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python project.py
```

When prompted, enter the document path:

```text
documents/sample.txt
or
documents/sample2.txt
```

To run the tests:

```bash
pytest -v
```

## Current Limitations and Future Improvements

At the moment, DocuMind works with plain-text files only. Sentence detection is based on punctuation, and keyword extraction uses a predefined list of common English words. The summarization approach is also frequency-based, so it doesn't understand the actual meaning or context of the document.

There are several things I'd like to explore next, including PDF support, analyzing multiple documents, generating structured reports, and eventually adding AI-powered summarization and semantic search.

I see DocuMind as a starting point that I can continue improving as I learn more about Python and Applied AI.

## Author
Ramandeep Kaur
