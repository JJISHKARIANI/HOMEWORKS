from sqlalchemy import create_engine, text, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

engine = create_engine('postgresql+psycopg2://postgres:121314@localhost:5432/test')

# with engine.connect() as connection:
#     result = connection.execute(text("SELECT * FROM students"))
#     for row in result:
#         print(row)


class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = 'students'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(nullable=False, unique=True)

Session = sessionmaker(bind=engine)
session = Session()

# students = session.query(Student).all()
# print(students)

# students = session.query(Student).filter(Student.id < 10).all()

# for student in students:
#     print(f'ID: {student.id}, Name: {student.name}, Email: {student.email}')

# student = session.query(Student).filter(Student.email == 'nika@example.com').first()
# print(f'ID: {student.id}, Name: {student.name}, Email: {student.email}')

# new_student = Student(name="New Student", email="new@example.com")
# session.add(new_student)
# session.commit()

# student1 = Student(name="John Doe", email="john11@example.com")
# student2 = Student(name="John Doe", email="john22@example.com")
# student3 = Student(name="John Doe", email="john33@example.com")

# new_students = [student1, student2, student3]
# session.add_all(new_students)
# session.commit()

# student = session.query(Student).filter(Student.id == 216).first()
# student.name = "Giorgi"
# session.commit()

# session.delete(student)
# session.commit()


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, default='John')
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

Base.metadata.create_all(engine)


session.close()