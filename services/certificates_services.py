from database.db import *
from models.certificates import certificates
from mysql.connector import Error
from utils.formatting import *


def add_certificate():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            student_id = int(input("Enter student id: "))
            certificate_no = int(input("Enter certificate number: "))
        except ValueError as e:
            raise ValueError("Student ID and Certificate number must be numbers.")
        
        issued_date = input("Enter issued date (yyyy-mm-dd): ").strip()

        if student_id <= 0:
            raise ValueError("Student id must be a positive integer.")
        if not issued_date:
            raise ValueError("Issued date is required.")
        if certificate_no <= 0:
            raise ValueError("Certificate number must be a positive integer.")

        cert = certificates(student_id, issued_date, certificate_no)
        query = "INSERT INTO certificates(student_id, issued_date, certificate_no) values(%s,%s,%s)"
        values = (cert.student_id, cert.issued_date, cert.certificate_no)
        cursor.execute(query, values)
        conn.commit()
        print("Certificate record created.")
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


def view_certificates():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        print_header("View All Certificates")
        cursor.execute("""
        SELECT c.certificate_id, s.student_id, s.student_name, c.issued_date, c.certificate_no
        FROM certificates c
        JOIN students s ON s.student_id = c.student_id
        ORDER BY c.certificate_id
        """)
        rows = cursor.fetchall()
        if not rows:
            print_error("No certificates found.")
        else:
            headers = ["Certificate ID", "Student ID", "Student Name", "Issued Date", "Certificate No"]
            print_table(headers, rows)
    except Error as e:
        if "doesn't exist" in str(e).lower():
            print_error(f"Table does not exist. {e}")
        else:
            print_error(f"Database error: {e}")
    finally:
        cursor.close()
        conn.close()


def search_certificate():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        search_by = input("Search by 1.Certificate ID or 2.Certificate number? Enter 1 or 2: ").strip()
        
        if search_by == "1":
            try:
                certificate_id = int(input("Enter certificate id: "))
            except ValueError:
                raise ValueError("Certificate ID must be a number.")
            query = "SELECT * FROM certificates WHERE certificate_id = %s"
            values = (certificate_id,)
        elif search_by == "2":
            try:
                certificate_no = int(input("Enter certificate number: "))
            except ValueError:
                raise ValueError("Certificate number must be a number.")
            query = "SELECT * FROM certificates WHERE certificate_no = %s"
            values = (certificate_no,)
        else:
            raise ValueError("Choice must be 1 or 2.")
        
        cursor.execute(query, values)
        row = cursor.fetchone()
        if row:
            print(f"certificate id: {row[0]}\nstudent id: {row[1]}\nissued date: {row[2]}\ncertificate no: {row[3]}")
        else:
            print("Certificate record not found.")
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


def update_certificate():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            certificate_id = int(input("Enter certificate id to update: "))
        except ValueError:
            raise ValueError("Certificate ID must be a number.")
        
        issue_date = input("Enter new issue date (yyyy-mm-dd): ").strip()
        certificate_no = input("Enter new certificate number: ").strip()
        
        if not issue_date or not certificate_no:
            raise ValueError("Issue date and certificate number are required.")
        
        try:
            certificate_no = int(certificate_no)
        except ValueError:
            raise ValueError("Certificate number must be a number.")
        
        query = "UPDATE certificates SET issued_date = %s, certificate_no = %s WHERE certificate_id = %s"
        values = (issue_date, certificate_no, certificate_id)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Certificate record not found.")
        else:
            conn.commit()
            print("Certificate updated.")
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


def delete_certificate():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    try:
        try:
            certificate_id = int(input("Enter certificate id to delete: "))
        except ValueError:
            raise ValueError("Certificate ID must be a number.")
        
        query = "DELETE FROM certificates WHERE certificate_id = %s"
        values = (certificate_id,)
        cursor.execute(query, values)
        if cursor.rowcount == 0:
            print("Certificate record not found.")
        else:
            conn.commit()
            print("Certificate deleted.")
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
