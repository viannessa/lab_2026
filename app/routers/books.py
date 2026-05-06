from typing import Annotated
from fastapi import APIRouter, Path, HTTPException, Query
from schemas.book import Book, books
from schemas.review import Review

books_router = APIRouter(prefix = "/books", tags = ["books"])
#la parte /books nell'url è gia fissata, non devo specificarla

@books_router.get("/")
def get_all_books(
        sort: Annotated[bool, Query(description = "Sort the books by the given field")]= False
) -> list[Book]:
    #1 tipizziamo il valore di ritorno dalla funzione
    """ Returns the list of available books."""
    if sort:
        return sorted(books.values(), key = lambda book: book.review )
    else:
        return list(books.values())

@books_router.get("/{id}")
def get_book_by_id(
        id: Annotated[int, Path(description = "The id of the book to retrieve")]
) -> Book:
    """Return the book with the given id"""
    try :
        return books[id]
    except KeyError:
        raise HTTPException(status_code=404, detail="Book not found")

@books_router.post("/{id}/review")
def add_review(
        id: Annotated[int, Path(description = "The id of the book to retrieve")],
        review: Review
):
    """Add a review to the book with the given id"""
    try:
        books[id].review = review.review #il primo è l'oggetto pydantic definito e il secondo è il campo all'interno
        return "Review added successfully"
    except KeyError:
        raise HTTPException(status_code=404, detail="Book not found")

@books_router.post("/")
def add_book(book:Book):
    """Add a book"""
    if book.id in books:
        raise HTTPException(status_code=403, detail="Book already exists")
    books[id] = book
    return "Book added successfully"

@books_router.put("/{id}")
def replace_book(
        id : Annotated[int, Path(description = "The id of the book to update")],
        book: Book):
    """Replace the book with thw given id"""

    if not id in books:
        raise HTTPException(status_code=404, detail="Book not found")
    books[id] = book
    return"Book replaced successfully"

#svuotare il dizionario dei libri
@books_router.delete("/")
def delete_all_books():
    """Delete all books"""
    books.clear()
    return "All books deleted successfully"

@books_router.delete("/{id}")
def delete_book(
        id: Annotated[int, Path(description = "The id of the book to delete")]
):
    """Delete the book with the given id"""
    if not id in books:
        raise HTTPException(status_code=404, detail="Book not found")
    del books[id]
    return "Book deleted successfully"