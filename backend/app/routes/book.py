from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookResponse
router = APIRouter(prefix="/books", tags=["Books"])

@router.get("",response_model=list[BookResponse],status_code=status.HTTP_200_OK)
def get_books(db: Session = Depends(get_db)):
    books = db.query(Book).all()
    return books


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return {"error": "Book not found"}
    return book


@router.post( "", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    new_book = Book(
    title=book.title,
    author=book.author,
    genre=book.genre,
    price=book.price,
    stock=book.stock,
    publication_year=book.publication_year
)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book




@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    existing_book = db.query(Book).filter(Book.id == book_id).first()
    if not existing_book:
        return {"error": "Book not found"}
    existing_book.title = book.title
    existing_book.author = book.author
    existing_book.genre = book.genre
    existing_book.price = book.price
    existing_book.stock = book.stock
    existing_book.publication_year = book.publication_year
    db.commit()
    db.refresh(existing_book)
    return existing_book



@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    existing_book = db.query(Book).filter(Book.id == book_id).first()
    if not existing_book:
        return {"error": "Book not found"}
    db.delete(existing_book)
    db.commit()
    return {"message": "Book deleted successfully"}