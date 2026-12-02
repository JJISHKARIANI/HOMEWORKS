SELECT COUNT(*) AS student_count FROM students

SELECT COUNT(name) FROM students

SELECT COUNT(*) AS course_count FROM courses

SELECT COUNT(student_id) AS student_count FROM enrollments

SELECT COUNT(course_id) AS course_count FROM enrollments

SELECT COUNT(DISTINCT student_id) AS student_count FROM enrollments

SELECT COUNT(DISTINCT course_id) AS course_count FROM enrollments


SELECT 
	MIN(grade) AS min_grade,
	MAX(grade) AS max_grade,
	AVG(grade) AS avg_grade,
	SUM(grade) AS sum_of_grades
FROM enrollments

SELECT 
	course_id,
	MIN(grade) AS min_grade,
	MAX(grade) AS max_grade,
	AVG(grade) AS avg_grade,
	SUM(grade) AS sum_of_grade
FROM enrollments
GROUP BY course_id


SELECT 
	student_id,
	MIN(grade) AS min_grade,
	MAX(grade) AS max_grade,
	AVG(grade) AS avg_grade,
	SUM(grade) AS sum_of_grade
FROM enrollments
GROUP BY student_id


SELECT course_id,
       AVG(grade) AS average_grade
FROM enrollments
WHERE grade > 80
GROUP BY course_id
HAVING AVG(grade) >= 80
ORDER BY average_grade DESC;


SELECT e.student_id,
       s.name,
       AVG(e.grade) AS average_grade
FROM enrollments e
JOIN students s 
	ON e.student_id = s.id
GROUP BY e.student_id, s.name;


ALTER TABLE courses ADD COLUMN end_date date 

ALTER TABLE courses DROP COLUMN start_date 


SELECT * FROM students order by name desc

CREATE INDEX idx_student_name ON students (name)

SELECT * FROM students WHERE name = 'Giorgi' OR email = 'giorgi@gmail.com'

CREATE INDEX idx_student_name_email_composite ON students (name, email)

EXPLAIN SELECT * FROM students WHERE name like 'Giorgi%'

CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE INDEX idx_courses_name_trgm ON courses USING GIN (name gin_trgm_ops);

EXPLAIN SELECT * FROM courses WHERE name like 'Math%'

SELECT indexname, tablename
FROM pg_indexes
WHERE tablename = 'students';


EXPLAIN SELECT * FROM students order by name desc limit 5


DROP INDEX idx_student_name


