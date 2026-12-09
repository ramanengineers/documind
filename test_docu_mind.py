import pytest

from docu_mind import (
    load_file,
    count_words,
    count_sentences,
    count_paragraphs,
    word_frequency_count,
    search_file,
    get_sentences,
    sentence_score,
    file_summary,
)


def test_load_document(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Hello Python!", encoding="utf-8")

    assert load_file(file_path) == "Hello Python!"


def test_load_document_missing_file():
    assert load_file("missing_file.txt") is None


def test_count_words():
    assert count_words("Python is powerful") == 3


def test_count_sentences():
    assert count_sentences("Hello! How are you? Fine.") == 3


def test_count_paragraphs():
    assert count_paragraphs("First paragraph.\n\nSecond paragraph.") == 2


def test_search_file():
    text = "Python is powerful. Java is popular."

    assert search_file(text, "Python") == [
        "Python is powerful."
    ]


def test_search_file_no_match():
    assert search_file("Python is powerful.", "Java") == []


def test_get_sentences():
    result = get_sentences("Hello. Welcome! How are you?")

    assert len(result) == 3


def test_word_frequency_count():
    result = word_frequency_count(
        "Python Python is powerful."
    )

    assert result["python"] == 2
    assert result["powerful"] == 1
    assert "is" not in result


def test_file_summary():
    text = (
        "Python is powerful. "
        "Python is useful. "
        "Java is another language."
    )

    summary = file_summary(text, 2)

    assert len(summary) == 2


def test_summarize_empty_document():
    assert file_summary("", 2) == []


def test_summarize_zero_limit():
    assert file_summary("Python is powerful.", 0) == []


def test_summarize_duplicate_sentences():
    text = "Python is powerful. Python is powerful."

    summary = file_summary(text, 2)

    assert len(summary) == 1



def test_count_words_empty_text():
    assert count_words("") == 0


def test_search_file_case_insensitive():
    text = "Python is powerful."

    assert search_file(text, "python") == [
        "Python is powerful."
    ]


def test_search_file_blank_query():
    assert search_file("Python is powerful.", "   ") == []


def test_sentence_score_without_meaningful_words():
    assert sentence_score("is the and") == []
    

def test_count_paragraphs_multiple_blank_lines():
    assert count_paragraphs(
        "First paragraph.\n\n\nSecond paragraph."
    ) == 2


def test_count_paragraphs_windows_line_endings():
    assert count_paragraphs(
        "First paragraph.\r\n\r\nSecond paragraph."
    ) == 2


def test_count_paragraphs_whitespace_only():
    assert count_paragraphs("   \n\n   ") == 0


def test_load_document_directory(tmp_path, capsys):
    directory = tmp_path / "documents"
    directory.mkdir()

    result = load_file(str(directory))

    assert result is None
    assert "directory" in capsys.readouterr().out.lower()


def test_load_document_permission_error(monkeypatch, capsys):
    def mock_open(*args, **kwargs):
        raise PermissionError

    monkeypatch.setattr("builtins.open", mock_open)

    result = load_file("restricted.txt")

    assert result is None
    assert "permission denied" in capsys.readouterr().out.lower()


def test_count_sentences_decimal_number():
    text = "Version 3.5 is out."
    assert count_sentences(text) == 1