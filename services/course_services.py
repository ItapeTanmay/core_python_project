from database.db import *
from services.student_services import *
from models.course import course
from mysql.connector import Error
from utils.formatting import *


def add_course():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        course_name = input("Enter course name: ").strip()
        duration = input("Enter duration of course in months: ").strip()
        fees = input("Enter fees: ").strip()

        if not course_name or not duration or not fees:
            raise ValueError("All fields are required. No field can be empty.")

        if not duration.isdigit() or int(duration) <= 0:
            raise ValueError("Duration must be a positive whole number.")

        try:
            fees = float(fees)
            if fees < 0:
                raise ValueError("Fees cannot be negative.")
        except ValueError:
            raise ValueError("Fees must be a valid number.")

        c = course(course_name, duration, fees)

        query = "INSERT INTO course(course_name,duration,fees) values(%s,%s,%s)"
        values = (c.course_name, c.duration, c.fees)

        cursor.execute(query, values)
        conn.commit()
        print("Course added")

    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def add_multiple_course():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    
    try:
        n = input("how many courses do you want to add: ").strip()
        if not n.isdigit():
            raise ValueError("Number must be a positive integer.")
        n = int(n)
        if n <= 0:
            raise ValueError("Number must be greater than zero.")
        
        cursor = conn.cursor()
        for _ in range(1, n + 1):
            try:
                course_name = input("Enter course name: ").strip()
                duration = input("Enter duration of course in months: ").strip()
                fees = input("Enter fees: ").strip()

                if not course_name or not duration or not fees:
                    raise ValueError("All fields are required. No field can be empty.")

                if not duration.isdigit() or int(duration) <= 0:
                    raise ValueError("Duration must be a positive whole number.")

                try:
                    fees_amount = float(fees)
                    if fees_amount < 0:
                        raise ValueError("Fees cannot be negative.")
                except ValueError:
                    raise ValueError("Fees must be a valid number.")

                c = course(course_name, duration, fees_amount)

                query = "INSERT INTO course(course_name,duration,fees) values(%s,%s,%s)"
                values = (c.course_name, c.duration, c.fees)

                cursor.execute(query, values)
                conn.commit()
            except ValueError as e:
                print(f"Input error for course {_}: {e}")
                continue
            except Error as e:
                if "doesn't exist" in str(e).lower():
                    print(f"Error: Table does not exist. {e}")
                else:
                    print(f"Database error: {e}")
                continue

        print("courses added")
    except ValueError as e:
        print(f"Input error: {e}")
    finally:
        cursor.close()
        conn.close()


def view_course():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("View All Courses")
        cursor.execute("SELECT course_id, course_name, duration, fees FROM course ORDER BY course_id")
        rows = cursor.fetchall()

        if not rows:
            print_error("No courses found in the database.")
            return

        headers = ["Course ID", "Course Name", "Duration", "Fees"]
        formatted_rows = [(row[0], row[1], row[2], format_currency(row[3])) for row in rows]
        print_table(headers, formatted_rows)

    except ValueError as e:
        print_error(f"Error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def update_course():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        course_id = input("Enter course id: ").strip()

        if not course_id.isdigit() or int(course_id) <= 0:
            raise ValueError("Course ID must be a positive whole number.")

        course_id = int(course_id)

        query = "SELECT * from course where course_id=%s"
        value = (course_id,)
        cursor.execute(query, value)
        rows = cursor.fetchall()

        if not rows:
            raise ValueError(f"No course found with ID: {course_id}")

        for row in rows:
            print(f"course name= {row[1]}\ncourse duration={row[2]}\ncourse price={row[3]}\n")

        course_name = input("Enter new course name: ").strip()
        duration = input("Enter new course duration (in months): ").strip()
        fees = input("Enter new fees: ").strip()

        if not course_name or not duration or not fees:
            raise ValueError("All fields are required. No field can be empty.")

        if not duration.isdigit() or int(duration) <= 0:
            raise ValueError("Duration must be a positive whole number.")

        try:
            fees_amount = float(fees)
            if fees_amount < 0:
                raise ValueError("Fees cannot be negative.")
        except ValueError:
            raise ValueError("Fees must be a valid number.")

        c = course(course_name, duration, fees_amount)

        query = "UPDATE course SET course_name=%s, duration=%s, fees=%s WHERE course_id=%s"
        value = (c.course_name, c.duration, c.fees, course_id)

        cursor.execute(query, value)
        conn.commit()
        print("Details updated!")

    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def delete_course():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        course_id = input("Enter course id: ").strip()

        if not course_id.isdigit() or int(course_id) <= 0:
            raise ValueError("Course ID must be a positive whole number.")

        course_id = int(course_id)

        query = "DELETE FROM course where course_id=%s"
        values = (course_id,)

        cursor.execute(query, values)

        if cursor.rowcount == 0:
            raise ValueError(f"No course found with ID: {course_id}")

        conn.commit()
        print("Course deleted successfully!")

    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def search_course_by_id():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    
    try:
        while True:
            try:
                course_id = int(input("enter course id: "))
                break
            except ValueError:
                print("Enter number only")
                continue
        
        query = "select * from course where course_id=%s"
        values = (course_id,)

        cursor.execute(query, values)
        rows = cursor.fetchone()

        if rows:
            print("--------------------")
            print(f"course id: {rows[0]}")
            print(f"course name: {rows[1]}")
            print(f"course duration: {rows[2]}")
            print(f"course fees: {rows[3]}")
            print("--------------------")
        else:
            print("Course not found\n")

    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def search_course_by_name():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        course_name = input("enter course name: ").strip()
        if not course_name:
            raise ValueError("Course name cannot be empty.")

        query = "select * from course where course_name=%s"
        values = (course_name,)
        cursor.execute(query, values)

        rows = cursor.fetchone()

        if rows:
            print(f"course id: {rows[0]}")
            print(f"course name: {rows[1]}")
            print(f"course duration: {rows[2]}")
            print(f"course fees: {rows[3]}")
        else:
            print("Course not found")

    except ValueError as e:
        print(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()
