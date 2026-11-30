create table students(
	id serial primary key,
	name varchar(20) not null,
	email varchar(50) unique not null
);

create table courses(
	id serial primary key,
	name varchar(20) not null,
	lecturer_name varchar(40),
	room_number varchar(15) unique
);

create table enrollments(
	id serial primary key,
	student_id integer not null,
	course_id integer not null,
	created_at timestamp default now()
)


insert into students (name, email) values 
	('Nika', 'nika@example.com'),
	('Ana', 'ana@example.com'),
	('Giorgi', 'giorgi@example.com'),
	('Nutsa', 'nutsa@example.com')


insert into courses (name, lecturer_name, room_number) values
	('Math', 'Dr. Lomidze', 'Room 205'),
	('History', 'Dr. Beridze', 'Room 110'),
	('Physics', 'Dr. Kapanadze', 'Room 305')

insert into enrollments (student_id, course_id) values 
	(1, 1),
	(1, 2),
	(2, 1),
	(3, 2)


select students.id, 
	students.name, 
	students.email, 
	enrollments.course_id, 
	enrollments.created_at
from students
inner join enrollments on students.id = student_id



select students.id, 
	students.name, 
	students.email, 
	enrollments.course_id, 
	enrollments.created_at
from students
left join enrollments on students.id = student_id



select students.id, 
	students.name, 
	students.email, 
	enrollments.course_id, 
	enrollments.created_at
from students
right join enrollments on students.id = student_id


select students.id, 
	students.name, 
	students.email, 
	enrollments.course_id, 
	enrollments.created_at
from students
full outer join enrollments on students.id = student_id



select students.id, 
	students.name, 
	students.email, 
	courses.name, 
	enrollments.created_at
from students
inner join enrollments on students.id = student_id
inner join courses on courses.id = course_id

select students.id, 
	students.name, 
	students.email, 
	courses.name, 
	enrollments.created_at
from students
left join enrollments on students.id = student_id
left join courses on courses.id = course_id


select students.id, 
	students.name, 
	students.email, 
	courses.name, 
	enrollments.created_at
from students
left join enrollments on students.id = student_id
right join courses on courses.id = course_id


select students.id, 
	students.name, 
	students.email, 
	courses.name, 
	enrollments.created_at
from students
left join enrollments on students.id = student_id
full outer join courses on courses.id = course_id


insert into enrollments (student_id, course_id) values 
	(1, 10)


alter table enrollments
	add constraint enrollments_student_id_students_id_fk foreign key
	(student_id) references students(id)

alter table enrollments 
	add constraint enrollments_course_id_courses_id_fk foreign key
	(course_id) references courses(id)


create table enrollments(
	id serial primary key,
	student_id integer references students(id),
	course_id integer references courses(id),
	created_at timestamp default now()
)