from sqlalchemy import create_engine, String, ForeignKey, select
import psycopg2
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship 

engine =  create_engine('postgresql+psycopg2://postgres:JABA2002@localhost:5432/homework')

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    author: Mapped[str] = mapped_column(nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=False)
    is_available: Mapped[bool] = mapped_column(nullable=False, default=True)
    page_count: Mapped[int] = mapped_column(nullable=True)
    isbn: Mapped[str] = mapped_column(String(70), unique=True, nullable=True)


class Reader(Base):
    __tablename__ = "reader" 

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(40), nullable=False)
    email: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)   

    enrollments = relationship('Enrollments', back_populates='reader')
     
class Enrollments(Base):
    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(primary_key=True)
    borrowed_by_id: Mapped[int] = mapped_column(ForeignKey('reader.id'))

    reader = relationship('Reader', back_populates='enrollments')
# Base.metadata.create_all(bind=engine)

