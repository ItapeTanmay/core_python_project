from database.db import *
from models.batches import batches
from mysql.connector import Error
from utils.formatting import *


# add batch
def add_batch():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Add New Batch")
        batch_name = input("  Enter batch name: ").strip()
        timing = input("  Enter batch timing (M for morning / E for evening): ").strip().upper()
        start_date = input("  Enter batch start date (yyyy-mm-dd): ").strip()
        
        try:
            course_id = int(input("  Enter course ID: "))
        except ValueError:
            raise ValueError("Course ID must be a number.")

        if not batch_name or not timing or not start_date:
            raise ValueError("All fields are required. No field can be empty.")

        if timing not in ["M", "E"]:
            raise ValueError("Timing must be 'M' for morning or 'E' for evening.")

        b = batches(batch_name, timing, start_date, course_id)

        query = "INSERT INTO batches(batch_name,timing,start_date,course_id) values(%s,%s,%s,%s)"
        values = (b.batch_name, b.timing, b.start_date, b.course_id)

        cursor.execute(query, values)
        conn.commit()
        batch_id = cursor.lastrowid
        print_success(f"Batch added successfully (Batch ID: {batch_id})")

    except ValueError as e:
        print_error(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


# view batches
def view_batch():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("View All Batches")
        cursor.execute("SELECT batch_id, batch_name, timing, start_date, course_id FROM batches ORDER BY batch_id")
        rows = cursor.fetchall()
        
        if not rows:
            print_error("No batches found in the database.")
            return
        
        headers = ["Batch ID", "Batch Name", "Timing", "Start Date", "Course ID"]
        print_table(headers, rows)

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


# search batches
def search_batch():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Search Batch")
        try:
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Batch ID must be a number.")

        query = "SELECT batch_id, batch_name, timing, start_date, course_id, faculty_id FROM batches WHERE batch_id = %s"
        values = (batch_id,)

        cursor.execute(query, values)
        rows = cursor.fetchone()

        if rows:
            headers = ["Batch ID", "Batch Name", "Timing", "Start Date", "Course ID", "Faculty ID"]
            print_table(headers, [rows])
        else:
            print_info(f"Batch ID {batch_id} not found")

    except ValueError as e:
        print_error(f"Input error: {e}")
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


# update batch details
def update_batch_details():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        try:
            batch_id = int(input("ENter batch id: "))
        except ValueError:
            raise ValueError("Batch ID must be a number.")

        batch_name = input("Enter new updated batch name: ").strip()
        timing = input("enter new timing: ").strip()
        
        try:
            course_id = int(input("New course id: "))
        except ValueError:
            raise ValueError("Course ID must be a number.")
        
        start_date = input("New start date for course: ").strip()

        if not batch_name or not timing or not start_date:
            raise ValueError("All fields are required. No field can be empty.")

        b = batches(batch_name, timing, start_date, course_id)

        query = "UPDATE batches SET batch_name=%s, timing=%s, start_date=%s, course_id=%s  WHERE batch_id=%s"   
        value = (b.batch_name, b.timing, b.start_date, b.course_id, batch_id)

        cursor.execute(query, value)
        if cursor.rowcount == 0:
            raise ValueError(f"No batch found with ID: {batch_id}")
        
        conn.commit()
        print("details updated!!!")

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


# delete batch
def delete_batch():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        try:
            batch_id = int(input("enter batch id: "))
        except ValueError:
            raise ValueError("Batch ID must be a number.")

        query = "DELETE FROM batches WHERE batch_id=%s"
        values = (batch_id,)

        cursor.execute(query, values)
        
        if cursor.rowcount == 0:
            raise ValueError(f"No batch found with ID: {batch_id}")

        conn.commit()
        print("batch deleted!!!")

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


# assign batches
def assign_batch_to_faculty():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        while True:
            try:
                batch_id = int(input("enter batch id: "))
                break
            except ValueError:
                print("Enter valid number only")
                continue
        
        while True:
            try:
                faculty_id = int(input("enter faculty to add: "))
                break
            except ValueError:
                print("Enter valid number only")
                continue

        query = "UPDATE batches SET faculty_id = %s where batch_id=%s"
        values = (faculty_id, batch_id)

        cursor.execute(query, values)
        if cursor.rowcount == 0:
            raise ValueError(f"No batch found with ID: {batch_id}")
        
        conn.commit()
        print("faculty added!")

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


# remove faculty from batch
def remove_faculty_from_batch():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        try:
            batch_id = int(input("Enter batch id to remove faculty: "))
            faculty_id = int(input("enter faculty id: "))
        except ValueError:
            raise ValueError("Batch ID and Faculty ID must be numbers.")

        query = "select * from batches where batch_id=%s and faculty_id=%s"
        values = (batch_id, faculty_id)

        cursor.execute(query, values)
        rows = cursor.fetchone()

        if rows:
            query = "UPDATE batches SET faculty_id = NULL WHERE batch_id=%s AND faculty_id=%s"
            values = (batch_id, faculty_id)

            cursor.execute(query, values)
            conn.commit()
            print("The faculty has been removed from the batch")
        else:
            print(f"faculty id {faculty_id} is not assigned to batch {batch_id}")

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


# view batch students
def view_batch_students():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        while True:
            try:
                batch_id = int(input("enter batch id: "))
                break
            except ValueError:
                print("Enter numbers only")
                continue

        query = "SELECT student_id,student_name,mobile,email from students where batch_id = %s"
        values = (batch_id,)

        cursor.execute(query, values)
        rows = cursor.fetchall()

        if rows:
            for row in rows:
                print("--------------------")
                print(f"student id: {row[0]}")
                print(f"student name: {row[1]}")
                print(f"student number: {row[2]}")
                print(f"student email: {row[3]}")
                print("--------------------")
        else:
            print("no students found in this batch")

    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()
    conn.close()