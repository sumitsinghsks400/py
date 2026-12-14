#import  sqlite3
#conn = sqlite3.connect("student.db")


import mysql.connector as sql

# Step 1: Connect to MySQL server
conn = sql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="sumit"
)

cursor = conn.cursor()

# Step 2: Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")

print("Database created successfully")

cursor.close()
conn.close()

# Step 3: Connect to student_db
conn = sql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="sumit",
    database="student_db"
)

cursor = conn.cursor()

print("MySQL connected successfully")

# Step 4: Create table
query = """
CREATE TABLE IF NOT EXISTS student (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    student_age INT NOT NULL,
    student_course VARCHAR(100) NOT NULL
)
"""

cursor.execute(query)

print("Student table created successfully")

# Step 5: Close connection
cursor.close()
conn.close()
