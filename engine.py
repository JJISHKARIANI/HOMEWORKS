from book import Book , Reader
from add import session

all_books = session.query(Book).all()
for i in all_books:
    print(f'ID: {i.id}, title: {i.title}, author: {i.author}, year: {i.published_year}')

available_books = session.query(Book).filter(Book.is_available == True).all()
for i in available_books:
    print(f'Available -> ID: {i.id}, Title: {i.title}, Author: {i.author}')

books_by_author = session.query(Book).filter(Book.author == "George Orwell").all()
for i in  books_by_author :
    print(f'By Author -> ID: {i.id}, Title: {i.title}, Author: {i.author}')   


book_to_borrow = session.query(Book).filter(Book.id == 1).first()
if book_to_borrow:
    Book.is_available = False
    session.commit()
    print(f'book {book_to_borrow.title} borrowed')
else:
    print("not found")


book_to_delete = session.query(Book).filter(Book.id == 2).first()
if book_to_delete:
    session.delete(book_to_delete)
    session.commit()
    print(f'book id={book_to_delete.id} deleted')
else:
    print(" book not found")



session.commit()
session.close()