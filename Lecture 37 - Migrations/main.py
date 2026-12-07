from sqlalchemy.orm import sessionmaker, joinedload
from models import engine, Student, Course, Enrollment
from sqlalchemy import select

Session = sessionmaker(bind=engine)
session = Session()

# students = [
#     Student(name="John", email='john@gmail.com'),
#     Student(name="Jane", email='jane@gmail.com'),
#     Student(name="Anna", email='anna@gmail.com'),
#     Student(name="Bob", email='bob@gmail.com'),
#     Student(name="Jack", email='jack@gmail.com')
# ]

# session.add_all(students)

# courses = [
#     Course(title="Python", credits=5),
#     Course(title="JavaScript", credits=5),
#     Course(title="SQL", credits=5),
#     Course(title="Java", credits=5),
#     Course(title="C#", credits=5),
# ]

# session.add_all(courses)

# session.commit()

# stmt = select(Student).where(Student.id == 1)

# students = session.scalars(stmt).all()

# student = session.scalars(stmt).first()

# print(student.id, student.name, student.email)

# print(students)

# stmt = select(Student.name)

# students = session.scalars(stmt).all()
# print(students)

# for student in students:
#     print(f"Name: {student}")


# stmt = select(Student.name, Student.email)

# students = session.execute(stmt).all()

# for student in students:
#     print(f"Name: {student.name}, Email: {student.email}")


# enrollment = Enrollment(student_id=1, course_id=1)
# session.add(enrollment)
# session.commit()


# student = session.scalars(select(Student).where(Student.id == 1)).first()
# print(student.id, student.name, student.email)

# course = session.scalars(select(Course).where(Course.id == 2)).first()
# print(course.id, course.title, course.credits)

# enrollment = Enrollment(student=student, course=course)

# session.add(enrollment)
# session.commit()


# stmt = select(Student).where(Student.id < 3)
# result = session.execute(stmt).all()

stmt = select(Student).options(joinedload(Student.enrollments)).where(Student.id < 3)
result = session.execute(stmt).unique().all()

# print(result)
for row in result:
    student = row[0]
    print(f"ID: {student.id}, Name: {student.name}, Email: {student.email}")
    
    for enrollment in student.enrollments:
        print(enrollment.id, enrollment.course.title)


session.close()

#   select student ID = 1
#         |
#   student.enrollments
#         |
#   select * from enrollments where student_id = 1