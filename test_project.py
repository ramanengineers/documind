
from collections import Counter

import pytest

from project import (
    load_document,
    count_words,
    count_sentences,
    count_paragraphs,
    analyze_keywords,
    search_document,
    split_sentences,
    calculate_word_frequencies,
    score_sentence,
    summarize_document,
)


def test_load_document(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Hello Python!", encoding="utf-8")

    assert load_document(file_path) == "Hello Python!"


def test_load_document_missing_file():
    assert load_document("missing_file.txt") is None


def test_count_words():
    assert count_words("Python is powerful") == 3


def test_count_sentences():
    assert count_sentences("Hello! How are you? Fine.") == 3


def test_count_paragraphs():
    assert count_paragraphs("First paragraph.\n\nSecond paragraph.") == 2


def test_analyze_keywords():
    result = analyze_keywords("Python Python is powerful.")
    assert result[0] == ("python", 2)


def test_search_document():
    text = "Python is powerful. Java is popular."

    assert search_document(text, "Python") == [
        "Python is powerful."
    ]


def test_search_document_no_match():
    assert search_document("Python is powerful.", "Java") == []


def test_split_sentences():
    result = split_sentences("Hello. Welcome! How are you?")

    assert len(result) == 3


def test_calculate_word_frequencies():
    result = calculate_word_frequencies(
        "Python Python is powerful."
    )

    assert result["python"] == 2
    assert result["powerful"] == 1
    assert "is" not in result


def test_score_sentence():
    frequencies = Counter({
        "python": 3,
        "useful": 1
    })

    assert score_sentence("Python is useful.", frequencies) == 2


def test_summarize_document():
    text = (
        "Python is powerful. "
        "Python is useful. "
        "Java is another language."
    )

    summary = summarize_document(text, 2)

    assert len(split_sentences(summary)) == 2


def test_summarize_empty_document():
    assert summarize_document("", 2) == ""


def test_summarize_zero_limit():
    assert summarize_document("Python is powerful.", 0) == ""


def test_summarize_invalid_limit():
    with pytest.raises(ValueError):
        summarize_document("Python is powerful.", 2.5)


def test_summarize_duplicate_sentences():
    text = "Python is powerful. Python is powerful."

    summary = summarize_document(text, 2)

    assert len(split_sentences(summary)) == 1



def test_count_words_empty_text():
    assert count_words("") == 0


def test_search_document_case_insensitive():
    text = "Python is powerful."

    assert search_document(text, "python") == [
        "Python is powerful."
    ]


def test_search_document_blank_query():
    assert search_document("Python is powerful.", "   ") == []


def test_score_sentence_without_meaningful_words():
    frequencies = Counter({"python": 2})

    assert score_sentence("is the and", frequencies) == 0


def test_summarize_boolean_limit():
    with pytest.raises(ValueError):
        summarize_document("Python is powerful.", True)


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

    result = load_document(str(directory))

    assert result is None
    assert "directory" in capsys.readouterr().out.lower()


def test_load_document_invalid_encoding(tmp_path, capsys):
    file_path = tmp_path / "invalid.txt"
    file_path.write_bytes(b"\x80\x81\x82")

    result = load_document(str(file_path))

    assert result is None
    assert "encoding" in capsys.readouterr().out.lower()


def test_load_document_permission_error(monkeypatch, capsys):
    def mock_open(*args, **kwargs):
        raise PermissionError

    monkeypatch.setattr("builtins.open", mock_open)

    result = load_document("restricted.txt")

    assert result is None
    assert "permission denied" in capsys.readouterr().out.lower()


def test_load_document_os_error(monkeypatch, capsys):
    def mock_open(*args, **kwargs):
        raise OSError("Disk error")

    monkeypatch.setattr("builtins.open", mock_open)

    result = load_document("document.txt")

    assert result is None
    assert "disk error" in capsys.readouterr().out.lower()
