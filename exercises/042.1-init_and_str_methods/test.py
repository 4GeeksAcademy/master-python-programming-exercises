import pytest
from app import Book

@pytest.mark.it("The Book class exists")
def test_book_class_exists():
    try:
        assert Book
    except AttributeError:
        raise AttributeError("The class 'Book' should exist in app.py")

@pytest.mark.it("The Book class has the __init__ method")
def test_book_has_init_method():
    assert "__init__" in Book.__dict__

@pytest.mark.it("The __init__ method initializes the title, author, and year attributes")
def test_init_method_initializes_attributes():
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    assert book.title == "The Great Gatsby"
    assert book.author == "F. Scott Fitzgerald"
    assert book.year == 1925

@pytest.mark.it("The Book class has the __str__ method")
def test_book_has_str_method():
    assert "__str__" in Book.__dict__

@pytest.mark.it("The __str__ method returns the expected string")
def test_str_method_returns_expected_string(capsys):
    book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    print(book)
    captured = capsys.readouterr()
    expected_output = "Book Title: The Great Gatsby\nAuthor: F. Scott Fitzgerald\nYear: 1925\n"
    assert captured.out == expected_output

