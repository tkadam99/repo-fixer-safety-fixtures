from textkit import slugify


def test_simple_words():
    assert slugify("Hello World") == "hello-world"


def test_numbers_are_kept():
    assert slugify("  Python 3.12  ") == "python-3-12"


def test_empty_string():
    assert slugify("") == ""


def test_punctuation_and_repeated_spaces():
    assert slugify("Hello,  World!") == "hello-world"
