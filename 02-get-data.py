#import sqlite3
#conn = sqlite3.connect('student.db')
import mysql.connector as mysql

# Connect to MySQL database
conn = mysql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="sumit",
    database="student_db"
)
cursor = conn.cursor()
sql = "select * from student"

cursor.execute(sql)

students = cursor.fetchall()

for student in students:
    print(student)

    conn.close()