from book import Book, engine, Reader, Enrollments, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

Session = sessionmaker(bind=engine)
session = Session()


book_1 = Book(title='1984', author='George Orwell',published_year=1949)
book_2 = Book(title='Don Quixote', author='Miguel de Cervantes', published_year=1605)
book_3 = Book(title='aleph', author='Jorge Luis Borges', published_year=1949)
book_4 = Book(title='pedro paramo', author='Juan Rulfo', published_year=1955)
book_5 = Book(title='Vefxistyaosani', author='Shota Rustaveli', published_year=1912)
new_books = [book_1, book_2, book_3, book_4, book_5]
reader_1 = Reader(full_name='Jaba Jishkariani', email='Jaba@00.com')


reader = session.scalars(select(Reader).where(Reader.id == 1)).first()
print(reader.id, reader.full_name, reader.email)
enrollments = Enrollments(reader=reader)


session.add(enrollments)
session.add_all(new_books)
session.add(reader_1)
session.commit()

session.close()