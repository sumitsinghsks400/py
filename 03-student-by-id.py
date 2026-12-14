import sqlite3
conn = sqlite3.connect('student.db')
cursor = conn.cursor()

student_id = input('Enter student ID: ')
sql = "select * from student where student_id = ?"
cursor.execute(sql, (student_id,))

student = cursor.fetchone()
print(student)

cursor.close()
conn.close()


