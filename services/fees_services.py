from database.db import *
from models.fees import fees
from mysql.connector import Error
from utils.formatting import *


def add_fee_record():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            student_id = int(input("Enter student id: "))
            total_fees = float(input("Enter total fees amount: "))
            paid_fees = float(input("Enter paid fees amount: "))
        except ValueError as e:
            raise ValueError("Student ID must be a number, and fees amounts must be valid numbers.")
        
        pending_fees = total_fees - paid_fees

        if student_id <= 0:
            raise ValueError("Student id must be a positive integer.")
        if total_fees < 0 or paid_fees < 0 or pending_fees < 0:
            raise ValueError("Amounts cannot be negative.")
        if paid_fees > total_fees:
            raise ValueError("Paid fees cannot exceed total fees.")

        fee = fees(student_id, total_fees, paid_fees, pending_fees)
        query = "INSERT INTO fees(student_id, total_fees, paid_fees, pending_fees) values(%s,%s,%s,%s)"
        values = (fee.student_id, fee.total_fees, fee.paid_fees, fee.pending_fees)
        cursor.execute(query, values)
        conn.commit()
        print("Fee record created.")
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


def view_fees():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        print_header("View All Fees Records")
        cursor.execute("""
        SELECT f.fees_id, s.student_id, s.student_name, f.total_fees, f.paid_fees, f.pending_fees
        FROM fees f
        JOIN students s ON s.student_id = f.student_id
        ORDER BY f.fees_id
        """)
        rows = cursor.fetchall()
        if not rows:
            print_error("No fee records found.")
        else:
            headers = ["Fees ID", "Student ID", "Student Name", "Total Fees", "Paid Fees", "Pending Fees"]
            formatted_rows = [
                (row[0], row[1], row[2], format_currency(row[3]), format_currency(row[4]), format_currency(row[5]))
                for row in rows
            ]
            print_table(headers, formatted_rows)
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def search_fee_record():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            fees_id = int(input("Enter fees id: "))
        except ValueError:
            raise ValueError("Fees ID must be a number.")
        
        query = "SELECT * FROM fees WHERE fees_id = %s"
        values = (fees_id,)
        cursor.execute(query, values)
        row = cursor.fetchone()
        if row:
            print(f"fees id: {row[0]}\nstudent id: {row[1]}\ntotal fees: {row[2]}\npaid fees: {row[3]}\npending fees: {row[4]}")
        else:
            print("Fee record not found.")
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


def update_fee_record():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            fees_id = int(input("Enter fees id to update: "))
            total_fees = float(input("Enter new total fees amount: "))
            paid_fees = float(input("Enter new paid fees amount: "))
        except ValueError as e:
            raise ValueError("Fees ID must be a number, and fees amounts must be valid numbers.")
        
        pending_fees = total_fees - paid_fees
        
        if fees_id <= 0:
            raise ValueError("Fees id must be a positive integer.")
        if total_fees < 0 or paid_fees < 0 or pending_fees < 0:
            raise ValueError("Amounts cannot be negative.")
        if paid_fees > total_fees:
            raise ValueError("Paid fees cannot exceed total fees.")
        
        query = "UPDATE fees SET total_fees = %s, paid_fees = %s, pending_fees = %s WHERE fees_id = %s"
        values = (total_fees, paid_fees, pending_fees, fees_id)
        cursor.execute(query, values)
        
        if cursor.rowcount == 0:
            raise ValueError(f"Fee record not found with ID: {fees_id}")
        
        conn.commit()
        print("Fee record updated.")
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


def delete_fee_record():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            fees_id = int(input("Enter fees id to delete: "))
        except ValueError:
            raise ValueError("Fees ID must be a number.")
        
        query = "DELETE FROM fees WHERE fees_id = %s"
        values = (fees_id,)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Fee record not found.")
        else:
            conn.commit()
            print("Fee record deleted.")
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
