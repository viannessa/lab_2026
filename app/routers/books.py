from typing import Annotated
from fastapi import APIRouter, Path
from schemas.book import Book, books
from schemas.review import Review

books_router = APIRouter(prefix = "/books", tags = ["books"])
#la parte /books nell'url è gia fissata, non devo specificarla

@books_router.get("/")
def get_all_books() -> list[Book]:
    #1 tipizziamo il valore di ritorno dalla funzione
    """ Returns the list of available books."""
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