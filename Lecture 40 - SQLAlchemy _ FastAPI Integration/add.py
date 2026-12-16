from sqlalchemy import select
from database import SessionLocal
from models.book import Book


def add_books():
    db = SessionLocal()
    try:
        exists = db.scalars(select(Book)).first()
        if exists is not None:
            return


        books = [
            Book(title="1984", author="George Orwell", pages=328, is_available=True),
            Book(title="The Hobbit", author="J.R.R. Tolkien", pages=310, is_available=True),
            Book(title="Crime and Punishment", author="Fyodor Dostoevsky", pages=671, is_available=False),
            Book(title="The Stranger", author="Albert Camus", pages=123, is_available=True)
        ]
   

        db.add_all(books)
        db.commit()
    finally:
        db.close()

add_books()