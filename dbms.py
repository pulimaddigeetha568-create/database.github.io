import mysql.connector
from mysql.connector import Error


def create_connection(host, user, password, database=None):
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            auth_plugin="mysql_native_password"
        )
        if conn.is_connected():
            print("Connected to MySQL")
            return conn
    except Error as e:
        print("Connection Error:", e)
    return None


def create_database(conn):
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS SchoolDB")
    print("Database ready")


def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Classes (
            class_id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            subject VARCHAR(50),
            score INT,
            FOREIGN KEY (student_id) REFERENCES Students(id)
        )
    """)

    conn.commit()
    print("Tables ready")


def reset_tables(conn):
    cursor = conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
    cursor.execute("TRUNCATE TABLE Classes")
    cursor.execute("TRUNCATE TABLE Students")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    conn.commit()
    print("Tables cleaned & auto-increment reset")


def insert_data(conn):
    cursor = conn.cursor()

    students = [
        ("Geetha", 20, "10th"),
        ("siddu", 21, "9th"),
        ("ashok", 19, "8th"),
        ("kavya", 18, "7th")
    ]

    cursor.executemany(
        "INSERT INTO Students (name, age, grade) VALUES (%s, %s, %s)",
        students
    )

    cursor.execute("SELECT id, name FROM Students")
    student_ids = {name: sid for sid, name in cursor.fetchall()}

    classes = [
        (student_ids["Geetha"], "Math", 85),
        (student_ids["Geetha"], "Science", 90),
        (student_ids["siddu"], "Math", 78),
        (student_ids["siddu"], "Science", 82),
        (student_ids["ashok"], "Math", 92),
        (student_ids["ashok"], "Science", 88)
    ]

    cursor.executemany(
        "INSERT INTO Classes (student_id, subject, score) VALUES (%s, %s, %s)",
        classes
    )

    conn.commit()
    print("Sample data inserted safely")


def display_data(conn):
    cursor = conn.cursor()

    print("\n--- Students ---")
    cursor.execute("SELECT * FROM Students")
    for row in cursor.fetchall():
        print(row)

    print("\n--- Student Scores (JOIN) ---")
    cursor.execute("""
        SELECT s.name, c.subject, c.score
        FROM Students s
        JOIN Classes c ON s.id = c.student_id
    """)
    for row in cursor.fetchall():
        print(row)


def update_and_delete(conn):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Students SET grade=%s WHERE name=%s",
        ("9th", "Geetha")
    )

    cursor.execute("""
        DELETE FROM Classes
        WHERE student_id IN (
            SELECT id FROM Students WHERE name=%s
        )
    """, ("charlie",))

    cursor.execute(
        "DELETE FROM Students WHERE name=%s",
        ("charlie",)
    )

    conn.commit()
    print("Update & delete completed safely")


if __name__ == "__main__":
    print("\n===== PYTHON DBMS PROGRAM STARTED =====\n")

    server = create_connection("localhost", "root", "Geetha@123")
    create_database(server)
    server.close()

    db = create_connection("localhost", "root", "Geetha@123", "SchoolDB")
    create_tables(db)
    reset_tables(db)
    insert_data(db)
    display_data(db)
    update_and_delete(db)
    display_data(db)

    db.close()
    print("\n===== PROGRAM COMPLETED SUCCESSFULLY =====")