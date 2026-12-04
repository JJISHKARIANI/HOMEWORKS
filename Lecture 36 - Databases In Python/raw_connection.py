import psycopg2

conn = psycopg2.connect(
    host="localhost", # 127.0.0.1
    port = 5432,
    dbname='PP-42',
    user='postgres',
    password='121314'
)

print("Connection established successfully!")

cursor = conn.cursor()

# cursor.execute('SELECT * FROM students')

# rows = cursor.fetchall()

# # print(rows)
# for row in rows:
#     print(f'ID: {row[0]}, Name: {row[1]}, Email: {row[2]}')

# cursor.execute('SELECT * FROM students WHERE id = 1')
# row = cursor.fetchone()

# # print(row)
# print(f'ID: {row[0]}, Name: {row[1]}, Email: {row[2]}')

max_id = 10

# cursor.execute(f'SELECT * FROM students WHERE id <= {max_id}')

cursor.execute('SELECT * FROM students WHERE id <= %s', (max_id,))
rows = cursor.fetchall()
for row in rows:
    print(f'ID: {row[0]}, Name: {row[1]}, Email: {row[2]}')

cursor.close()
conn.close()