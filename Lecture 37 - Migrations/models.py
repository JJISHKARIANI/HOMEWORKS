from sqlalchemy import create_engine, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime

engine = create_engine("postgresql+psycopg2://postgres:121314@localhost:5432/test")

class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = 'students'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(70), unique=True)
    birthdate: Mapped[datetime] = mapped_column(nullable=True)

    enrollments = relationship('Enrollment', back_populates='student')


class Course(Base):
    __tablename__ = 'courses'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    credits: Mapped[int]
    lecturer_name: Mapped[str] = mapped_column(String(50), nullable=True)

    enrollments = relationship('Enrollment', back_populates='course')


class Enrollment(Base):
    __tablename__ = 'enrollments'

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey('students.id'))
    course_id: Mapped[int] = mapped_column(ForeignKey('courses.id'))

    student = relationship('Student', back_populates='enrollments')
    course = relationship("Course", back_populates="enrollments")


Base.metadata.create_all(engine)