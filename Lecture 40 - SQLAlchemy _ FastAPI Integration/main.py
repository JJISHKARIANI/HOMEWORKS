from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import  Session  
from sqlalchemy import select
from schema import BookSchema, BookResponseSchema 
from database import get_db, init_db
from models.book import Book



app = FastAPI(title="Books API")
init_db()

@app.get('/book', response_model=BookResponseSchema)
def get_all_books(available: bool | None = None , db: Session = Depends(get_db)):
    stmt = select(Book).order_by(Book.id)

    if available is not None:
        stmt = stmt.where(Book.is_available == available)

    result = db.scalars(stmt).all()
    return {
        'book': result
    }

def get_book_or_404(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.execute(stmt).scalars().first()

    if book is None:
        raise HTTPException(404, detail="Book not found")
    return book




@app.get('/book,{book_id}', response_model=BookSchema)
def get_book_by_id(book: Book = Depends(get_book_or_404)):
    return book


@app.delete('/book,{book_id}', response_model=BookSchema)
def delete_book_by_id(book: Book = Depends(get_book_or_404), db: Session = Depends(get_db)):
    db.delete(book)
    db.commit()
    return book



