from database.db import *
from models.student import student
from models.fees import fees
from models.fee_transactions import fee_transactions
from mysql.connector import Error
from datetime import datetime
from utils.formatting import *

# add students

def add_students():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Student Admission")
        
        print("\n--- Student Details ---")
        student_name = input("  Enter student name: ").strip()
        mobile = input("  Enter student mobile: ").strip()
        email = input("  Enter student email: ").strip()
        address = input("  Enter student address: ").strip()
        admission_date = input("  Enter student admission date (yyyy-mm-dd): ").strip()
        
        try:
            course_id = int(input("  Enter course ID: "))
        except ValueError:
            raise ValueError("Course ID must be a number.")
        
        try:
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Batch ID must be a number.")

        if not student_name or not mobile or not email or not address or not admission_date:
            raise ValueError("All fields are required. No field can be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format.")

        # Collect fees information
        print("\n--- Fees Details ---")
        try:
            total_fees = float(input("  Enter total fees amount: "))
        except ValueError:
            raise ValueError("Total fees must be a valid number.")
        
        try:
            paid_fees = float(input("  Enter paid fees amount (on admission): "))
        except ValueError:
            raise ValueError("Paid fees must be a valid number.")

        # Validate fees
        if total_fees < 0:
            raise ValueError("Total fees cannot be negative.")
        if paid_fees < 0:
            raise ValueError("Paid fees cannot be negative.")
        if paid_fees > total_fees:
            raise ValueError("Paid fees cannot exceed total fees.")

        pending_fees = total_fees - paid_fees

        # Insert student
        s = student(student_name, mobile, email, address, admission_date, batch_id, course_id)
        query = "INSERT INTO students(student_name,mobile,email,address,admission_date,course_id,batch_id) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        value = (s.student_name, s.mobile, s.email, s.address, s.admission_date, s.course_id, s.batch_id)
        cursor.execute(query, value)
        conn.commit()
        
        # Get the inserted student ID
        student_id = cursor.lastrowid
        print_success(f"Student added successfully (ID: {student_id})")

        # Insert fees record
        fee = fees(student_id, total_fees, paid_fees, pending_fees)
        fee_query = "INSERT INTO fees(student_id, total_fees, paid_fees, pending_fees) VALUES(%s,%s,%s,%s)"
        fee_values = (fee.student_id, fee.total_fees, fee.paid_fees, fee.pending_fees)
        cursor.execute(fee_query, fee_values)
        conn.commit()
        print_success(f"Fee record created - Total: {format_currency(total_fees)}, Paid: {format_currency(paid_fees)}, Pending: {format_currency(pending_fees)}")

        # If paid fees is greater than 0, insert fee transaction
        if paid_fees > 0:
            fees_id = cursor.lastrowid
            payment_date = admission_date  # Use admission date as payment date
            print("\n--- Payment Details ---")
            payment_mode = input("  Enter payment mode (cash/card/upi/netbanking/cheque): ").strip().lower()

            allowed_modes = {"cash", "card", "upi", "netbanking", "cheque"}
            if payment_mode not in allowed_modes:
                raise ValueError(f"Payment mode must be one of: {', '.join(sorted(allowed_modes))}")

            transaction = fee_transactions(fees_id, paid_fees, payment_date, payment_mode)
            transaction_query = "INSERT INTO fees_transaction(fees_id, amount, payment_date, payment_mode) VALUES(%s,%s,%s,%s)"
            transaction_values = (transaction.fees_id, transaction.amount, transaction.payment_date, transaction.payment_mode)
            cursor.execute(transaction_query, transaction_values)
            conn.commit()
            print_success(f"Fee transaction recorded - Amount: {format_currency(paid_fees)}, Mode: {payment_mode.upper()}, Date: {payment_date}")

    except ValueError as e:
        print_error(f"Input error: {e}")
        conn.rollback()
    except Error as e:
        conn.rollback()
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


# delete student

def delete_student():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        mobile = input("enter student mobile: ").strip()

        if not mobile:
            raise ValueError("Mobile number cannot be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        s = student(student_name=None, mobile=mobile, email=None, address=None, admission_date=None)

        query = "DELETE FROM students WHERE mobile=%s"
        value = (s.mobile,)
        cursor.execute(query, value)

        if cursor.rowcount == 0:
            raise ValueError(f"No student found with mobile number: {mobile}")

        conn.commit()
        print("student deleted")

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


# update student

def update_student():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        mobile = input("Enter mobile number: ").strip()

        if not mobile:
            raise ValueError("Mobile number cannot be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        s = student(student_name=None, mobile=mobile, email=None, address=None, admission_date=None)

        query = "SELECT * FROM students where mobile=%s"
        value = (s.mobile,)
        cursor.execute(query, value)

        rows = cursor.fetchone()

        if rows is None:
            raise ValueError(f"No student found with mobile number: {mobile}")

        for row in rows:
            print(row)

        student_name = input("Enter new name: ").strip()
        new_mobile = input("Enter new mobile number: ").strip()
        email = input("enter new email: ").strip()
        address = input("enter new address: ").strip()
        admission_date = input("enter new admission date(format:yyyy-mm-dd): ").strip()
        id = input("enter id: ").strip()

        if not student_name or not new_mobile or not email or not address or not admission_date or not id:
            raise ValueError("All fields are required. No field can be empty.")

        if not new_mobile.isdigit():
            raise ValueError("New mobile number must contain digits only.")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format.")

        if not id.isdigit():
            raise ValueError("Student ID must be a number.")

        s = student(student_name, new_mobile, email, address, admission_date)
        query = "UPDATE students SET student_name=%s, mobile=%s, email=%s, address=%s, admission_date=%s WHERE student_id=%s"
        value = (s.student_name, s.mobile, s.email, s.address, s.admission_date, id)
        cursor.execute(query, value)
        conn.commit()
        print("student edited")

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


# search students

def search_student():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Search Student")
        mobile = input("  Enter mobile number: ").strip()

        if not mobile:
            raise ValueError("Mobile number cannot be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        query = "SELECT student_id, student_name, mobile, email, address, admission_date, batch_id, course_id FROM students WHERE mobile=%s"
        value = (mobile,)
        cursor.execute(query, value)

        row = cursor.fetchone()

        if row is None:
            print_info(f"No student found with mobile number: {mobile}")
        else:
            headers = ["Student ID", "Name", "Mobile", "Email", "Address", "Admission Date", "Batch ID", "Course ID"]
            print_table(headers, [row])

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


# show students

def show_student():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("View All Students")
        cursor.execute("SELECT student_id, student_name, mobile, email, address, admission_date, batch_id, course_id FROM students ORDER BY student_id")
        rows = cursor.fetchall()

        if not rows:
            print_error("No students found in the database.")
            return

        headers = ["Student ID", "Name", "Mobile", "Email", "Address", "Admission Date", "Batch ID", "Course ID"]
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



