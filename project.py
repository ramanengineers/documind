
import re
from collections import Counter


STOP_WORDS = {
    "the", "is", "and", "a", "an", "in",
    "to", "of", "it", "from", "we", "us",
    "for", "with", "are", "this", "that"
}


def get_document_path():
    """Ask the user for a document path."""
    while True:
        file_path = input(
            "\nEnter the document path (or 'q' to quit): "
        ).strip()

        if file_path.lower() == "q":
            return None

        if not file_path:
            print("Error: File path cannot be empty.")
            continue

        return file_path


def load_document(file_path):
    """Read a text document and return its contents."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        print("Error: Document not found.")

    except PermissionError:
        print("Error: Permission denied.")

    except IsADirectoryError:
        print("Error: The provided path is a directory.")

    except UnicodeDecodeError:
        print("Error: Unable to read the file. Invalid text encoding.")

    except OSError as error:
        print(f"Error reading document: {error}")

    return None


def count_words(text):
    """Count the total number of words."""
    return len(text.split())


def count_sentences(text):
    """Count sentences ending with '.', '?' or '!'."""
    sentences = re.split(r'[.!?]+', text)
    return len([sentence for sentence in sentences if sentence.strip()])


def count_paragraphs(text):
    """Count non-empty paragraphs."""
    paragraphs = re.split(r'\n\s*\n', text.strip())
    return len([
        paragraph for paragraph in paragraphs
        if paragraph.strip()
    ])


def analyze_keywords(text):
    """Find the five most frequently used meaningful words."""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    keywords = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return Counter(keywords).most_common(5)


def search_document(text, query):
    """Find sentences containing a complete word or phrase."""
    if not query.strip():
        return []

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    results = []

    pattern = rf'(?<!\w){re.escape(query.strip())}(?!\w)'

    for sentence in sentences:
        if re.search(pattern, sentence, re.IGNORECASE):
            results.append(sentence.strip())

    return results


def split_sentences(text):
    """Split text into individual sentences."""
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [sentence for sentence in sentences if sentence]


def calculate_word_frequencies(text):
    """Calculate the frequency of meaningful words."""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    meaningful_words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return Counter(meaningful_words)


def score_sentence(sentence, word_frequencies):
    """Calculate the average frequency score of a sentence."""
    words = re.findall(r'\b[a-zA-Z]+\b', sentence.lower())

    meaningful_words = [
        word for word in words
        if word in word_frequencies
    ]

    if not meaningful_words:
        return 0

    total_score = sum(
        word_frequencies[word] for word in meaningful_words
    )

    return total_score / len(meaningful_words)


def summarize_document(text, sentence_limit=2):
    """Generate a frequency-based extractive summary."""

    if not isinstance(sentence_limit, int) or isinstance(sentence_limit, bool):
        raise ValueError("Sentence limit must be an integer.")

    if not text.strip() or sentence_limit <= 0:
        return ""

    sentences = split_sentences(text)
    word_frequencies = calculate_word_frequencies(text)

    scored_sentences = []
    seen_sentences = set()

    for index, sentence in enumerate(sentences):
        normalized_sentence = sentence.strip().lower()

        if normalized_sentence in seen_sentences:
            continue

        seen_sentences.add(normalized_sentence)

        score = score_sentence(sentence, word_frequencies)

        scored_sentences.append((score, index, sentence))

    ranked_sentences = sorted(
        scored_sentences,
        key=lambda item: item[0],
        reverse=True
    )

    selected_sentences = ranked_sentences[:sentence_limit]

    # Restore original document order.
    selected_sentences.sort(key=lambda item: item[1])

    return " ".join(
        sentence for score, index, sentence in selected_sentences
    )


def display_analysis(document):
    """Display document statistics and top keywords."""
    print("\nDocument Analysis")
    print("-----------------")

    print("Total Words:", count_words(document))
    print("Total Sentences:", count_sentences(document))
    print("Total Paragraphs:", count_paragraphs(document))

    print("\nTop 5 Keywords:")

    top_keywords = analyze_keywords(document)

    if not top_keywords:
        print("No meaningful keywords found.")
    else:
        for word, frequency in top_keywords:
            print(f"{word}: {frequency}")


def perform_search(document):
    """Search the document for a word or phrase."""
    search_query = input("\nEnter a word or phrase to search: ")

    search_results = search_document(document, search_query)

    print("\nSearch Results:")

    if search_results:
        for result in search_results:
            print("-", result)
    else:
        print("No matching sentences found.")


def display_summary(document):
    """Generate and display a document summary."""
    print("\nDocument Summary")
    print("----------------")

    summary = summarize_document(document)

    if summary:
        print(summary)
    else:
        print("No summary available.")


def display_menu():
    """Display the main application menu."""
    print("\n========================================")
    print("                 DOCUMIND")
    print("       Intelligent Document Analyzer")
    print("========================================")
    print("\n1. Analyze document")
    print("2. Search document")
    print("3. Generate summary")
    print("4. Load another document")
    print("5. Exit")


def main():
    """Run the DocuMind application."""

    document = None
    file_path = None

    while True:

        # Load a document if one is not already loaded.
        if document is None:
            file_path = get_document_path()

            if file_path is None:
                print("Goodbye!")
                return

            document = load_document(file_path)

            if document is None:
                continue

            print("\nDocument loaded successfully!")

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_analysis(document)

        elif choice == "2":
            perform_search(document)

        elif choice == "3":
            display_summary(document)

        elif choice == "4":
            document = None
            file_path = None

        elif choice == "5":
            print("\nThank you for using DocuMind. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
