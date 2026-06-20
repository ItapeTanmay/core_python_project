from database.db import *
from models.followups import *
from mysql.connector import Error
from utils.formatting import *


def create_followup():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            student_id = int(input("Enter student id: "))
        except ValueError:
            raise ValueError("Student ID must be a number.")
        
        followup_date = input("Enter followup date (yyyy-mm-dd): ").strip()
        reason = input("Enter reason: ").strip()
        next_followup_date = input("Enter next followup date (yyyy-mm-dd): ").strip()
        remarks = input("Enter remarks: ").strip()

        if student_id <= 0:
            raise ValueError("Student id must be a positive integer.")
        if not followup_date or not reason or not next_followup_date or not remarks:
            raise ValueError("All followup fields are required.")

        f = followups(student_id, followup_date, reason, next_followup_date, remarks)
        query = "INSERT INTO followups(student_id, followup_date, reason, next_followup_date, remarks) values(%s,%s,%s,%s,%s)"
        values = (f.student_id, f.followup_date, f.reason, f.next_followup_date, f.remarks)
        cursor.execute(query, values)
        conn.commit()
        print("Followup created.")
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


def view_followups():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        print_header("View All Followups")
        cursor.execute("""
        SELECT f.followup_id, s.student_id, s.student_name, f.followup_date, f.reason, f.next_followup_date, f.remarks
        FROM followups f
        JOIN students s ON s.student_id = f.student_id
        ORDER BY f.followup_date DESC, f.followup_id DESC
        """)
        rows = cursor.fetchall()
        if not rows:
            print_error("No followups found.")
        else:
            headers = ["Followup ID", "Student ID", "Student Name", "Followup Date", "Reason", "Next Followup", "Remarks"]
            print_table(headers, rows)
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def search_followup():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            followup_id = int(input("Enter followup id: "))
        except ValueError:
            raise ValueError("Followup ID must be a number.")
        
        query = "SELECT * FROM followups WHERE followup_id = %s"
        values = (followup_id,)
        cursor.execute(query, values)
        row = cursor.fetchone()
        if row:
            print(f"followup id: {row[0]}\nstudent id: {row[1]}\nfollowup date: {row[2]}\nreason: {row[3]}\nnext followup: {row[4]}\nremarks: {row[5]}")
        else:
            print("Followup not found.")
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


def update_followup():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            followup_id = int(input("Enter followup id to update: "))
        except ValueError:
            raise ValueError("Followup ID must be a number.")
        
        followup_date = input("Enter new followup date (yyyy-mm-dd): ").strip()
        reason = input("Enter new reason: ").strip()
        next_followup_date = input("Enter new next followup date (yyyy-mm-dd): ").strip()
        remarks = input("Enter new remarks: ").strip()

        if followup_id <= 0:
            raise ValueError("Followup id must be a positive integer.")
        if not followup_date or not reason or not next_followup_date or not remarks:
            raise ValueError("All followup fields are required.")

        query = "UPDATE followups SET followup_date = %s, reason = %s, next_followup_date = %s, remarks = %s WHERE followup_id = %s"
        values = (followup_date, reason, next_followup_date, remarks, followup_id)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Followup not found.")
        else:
            conn.commit()
            print("Followup updated.")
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


def delete_followup():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            followup_id = int(input("Enter followup id to delete: "))
        except ValueError:
            raise ValueError("Followup ID must be a number.")
        
        query = "DELETE FROM followups WHERE followup_id = %s"
        values = (followup_id,)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Followup not found.")
        else:
            conn.commit()
            print("Followup deleted.")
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
