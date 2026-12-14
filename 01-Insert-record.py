
#import sqlite3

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

# Get student details
student_name = input("Enter student name: ")
student_age = int(input("Enter student age: "))
student_course = input("Enter student course: ")

# Insert query
query = """
INSERT INTO student
(student_name, student_age, student_course)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (student_name, student_age, student_course))

conn.commit()

print("Student inserted successfully")

cursor.close()
conn.close()
