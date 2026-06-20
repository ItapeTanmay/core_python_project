from database.db import *
from models.attendence import *
from mysql.connector import Error
from utils.formatting import *

def mark_attendence():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Mark Attendance")
        try:
            student_id = int(input("  Enter student ID: "))
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Student ID and Batch ID must be numbers.")

        attendance_date = input("  Enter date (yyyy-mm-dd): ").strip()
        status = input("  Enter status (Present/Absent): ").strip().capitalize()

        if not attendance_date or not status:
            raise ValueError("All fields are required.")

        if status not in ["Present", "Absent"]:
            raise ValueError("Status must be either 'Present' or 'Absent'.")

        a = attendence(student_id, batch_id, attendance_date, status)

        query = "INSERT INTO attendance(student_id,batch_id,attendance_date,status) values(%s,%s,%s,%s)"
        values = (a.student_id, a.batch_id, a.attendence_date, a.status)

        cursor.execute(query, values)
        conn.commit()
        print_success(f"Attendance marked successfully for Student ID {student_id} as {status} on {attendance_date}")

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


def view_attendence():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("View All Attendance Records")
        cursor.execute("""
        SELECT s.student_id, s.student_name, b.batch_name, a.attendance_date, a.status from 
        attendance a
        JOIN students s ON s.student_id = a.student_id
        JOIN batches b ON b.batch_id = a.batch_id
        ORDER BY a.attendance_date DESC
        """)
        rows = cursor.fetchall()

        if not rows:
            print_error("No attendance records found in the database.")
            return

        headers = ["Student ID", "Student Name", "Batch Name", "Date", "Status"]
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


def search_attendance():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Search Student Attendance")
        try:
            student_id = int(input("  Enter student ID: "))
        except ValueError:
            raise ValueError("Student ID must be a number.")

        query = """
        SELECT s.student_id, s.student_name, b.batch_name, a.attendance_date, a.status from 
        attendance a
        JOIN students s ON s.student_id = a.student_id
        JOIN batches b ON b.batch_id = a.batch_id
        WHERE a.student_id = %s
        ORDER BY a.attendance_date DESC
        """
        values = (student_id,)

        cursor.execute(query, values)
        rows = cursor.fetchall()

        if not rows:
            print_info(f"No attendance records found for student ID: {student_id}")
        else:
            headers = ["Student ID", "Student Name", "Batch Name", "Date", "Status"]
            print_table(headers, rows)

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


def update_attendance():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Update Attendance")
        try:
            student_id = int(input("  Enter student ID: "))
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Student ID and Batch ID must be numbers.")

        attendance_date = input("  Enter attendance date (yyyy-mm-dd): ").strip()
        status = input("  Enter new status (Present/Absent): ").strip().capitalize()

        if not attendance_date or not status:
            raise ValueError("All fields are required.")

        if status not in ["Present", "Absent"]:
            raise ValueError("Status must be either 'Present' or 'Absent'.")

        a = attendence(student_id, batch_id, attendance_date, status)

        query = "UPDATE attendance SET attendance_date=%s, status=%s WHERE student_id = %s AND batch_id = %s"
        values = (a.attendence_date, a.status, a.student_id, a.batch_id)

        cursor.execute(query, values)
        
        if cursor.rowcount == 0:
            raise ValueError(f"No attendance record found for student ID {student_id} in batch ID {batch_id}")

        conn.commit()
        print_success(f"Attendance updated successfully for Student ID {student_id}")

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


def delete_attendance():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Delete Attendance")
        try:
            student_id = int(input("  Enter student ID: "))
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Student ID and Batch ID must be numbers.")

        attendance_date = input("  Enter date (yyyy-mm-dd): ").strip()

        if not attendance_date:
            raise ValueError("Attendance date is required.")

        a = attendence(student_id, batch_id, attendance_date, status=None)

        query = "DELETE FROM attendance WHERE student_id = %s AND attendance_date = %s AND batch_id = %s"
        values = (a.student_id, a.attendence_date, a.batch_id)

        cursor.execute(query, values)

        if cursor.rowcount == 0:
            raise ValueError(f"No attendance record found to delete.")

        conn.commit()
        print_success(f"Attendance record deleted successfully for Student ID {student_id} on {attendance_date}")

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


def search_attendance_by_date():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        attendance_date = input("enter date(yyyy-mm-dd): ").strip()
        status = input("enter status to check(present/absent): ").strip()

        if not attendance_date or not status:
            raise ValueError("Attendance date and status are required.")

        query = """
        SELECT a.student_id,
               s.student_name,
               a.batch_id,
               s.course_id,
               a.attendance_date,
               a.status
        FROM attendance a
        JOIN students s ON s.student_id = a.student_id
        WHERE a.attendance_date = %s AND a.status = %s
        """
        values = (attendance_date, status)

        cursor.execute(query, values)
        rows = cursor.fetchall()

        if not rows:
            print(f"No attendance records found for date {attendance_date} with status {status}")
        else:
            print("===============================================")
            print("Student ID | Student Name | Batch ID | Course ID | Date | Status")
            print("===============================================")
            for row in rows:
                print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")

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


def attendance_summary_by_date():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Attendance Summary by Date")
        attendance_date = input("  Enter date (yyyy-mm-dd): ").strip()

        if not attendance_date:
            raise ValueError("Attendance date is required.")

        query = """
        SELECT b.batch_name,
               SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present_count,
               SUM(CASE WHEN a.status = 'Absent' THEN 1 ELSE 0 END) AS absent_count,
               COUNT(*) AS total
        FROM attendance a
        JOIN batches b ON b.batch_id = a.batch_id
        WHERE a.attendance_date = %s
        GROUP BY b.batch_id, b.batch_name
        ORDER BY b.batch_name
        """
        values = (attendance_date,)

        cursor.execute(query, values)
        rows = cursor.fetchall()

        if not rows:
            print_info(f"No attendance records found for date {attendance_date}")
        else:
            print(f"\n  Date: {attendance_date}\n")
            headers = ["Batch Name", "Present", "Absent", "Total", "Present %"]
            formatted_rows = []
            for row in rows:
                batch_name, present, absent, total = row
                percentage = (present / total * 100) if total > 0 else 0
                formatted_rows.append((batch_name, present, absent, total, f"{percentage:.1f}%"))
            
            print_table(headers, formatted_rows)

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


def total_present_or_absent_student():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Count Students by Status")
        status = input("  Enter status to check (Present/Absent): ").strip().capitalize()

        if not status:
            raise ValueError("Status is required.")

        if status not in ["Present", "Absent"]:
            raise ValueError("Status must be either 'Present' or 'Absent'.")

        query = """
        SELECT COUNT(*) from 
        attendance 
        where status = %s
        """
        values = (status,)

        cursor.execute(query, values)
        rows = cursor.fetchone()

        if rows[0] == 0:
            print_info(f"No attendance records found with status: {status}")
        else:
            print(f"\n  Total {status} students: {rows[0]}\n")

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


def attendance_report_by_date_detailed():
    """Show detailed list of all students (present and absent) for a specific date"""
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Detailed Attendance Report by Date")
        attendance_date = input("  Enter date (yyyy-mm-dd): ").strip()

        if not attendance_date:
            raise ValueError("Attendance date is required.")

        # Get Present Students
        present_query = """
        SELECT s.student_id, s.student_name, b.batch_name
        FROM attendance a
        JOIN students s ON s.student_id = a.student_id
        JOIN batches b ON b.batch_id = a.batch_id
        WHERE a.attendance_date = %s AND a.status = 'Present'
        ORDER BY b.batch_name, s.student_name
        """

        # Get Absent Students
        absent_query = """
        SELECT s.student_id, s.student_name, b.batch_name
        FROM attendance a
        JOIN students s ON s.student_id = a.student_id
        JOIN batches b ON b.batch_id = a.batch_id
        WHERE a.attendance_date = %s AND a.status = 'Absent'
        ORDER BY b.batch_name, s.student_name
        """

        cursor.execute(present_query, (attendance_date,))
        present_rows = cursor.fetchall()

        cursor.execute(absent_query, (attendance_date,))
        absent_rows = cursor.fetchall()

        if not present_rows and not absent_rows:
            print_info(f"No attendance records found for date {attendance_date}")
            return

        print(f"\n  📅 Date: {attendance_date}\n")

        if present_rows:
            print_divider()
            print("\n  ✓ STUDENTS PRESENT\n")
            headers = ["Student ID", "Student Name", "Batch Name"]
            print_table(headers, present_rows)

        if absent_rows:
            print_divider()
            print("\n  ✗ STUDENTS ABSENT\n")
            headers = ["Student ID", "Student Name", "Batch Name"]
            print_table(headers, absent_rows)

        # Summary
        print_divider()
        total = len(present_rows) + len(absent_rows)
        present_pct = (len(present_rows) / total * 100) if total > 0 else 0
        print(f"\n  Summary: {len(present_rows)} Present | {len(absent_rows)} Absent | Total: {total} ({present_pct:.1f}% Present)\n")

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


def attendance_report_by_batch_date():
    """Show attendance details for a specific batch on a specific date"""
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("Attendance Report by Batch and Date")
        try:
            batch_id = int(input("  Enter batch ID: "))
        except ValueError:
            raise ValueError("Batch ID must be a number.")

        attendance_date = input("  Enter date (yyyy-mm-dd): ").strip()

        if not attendance_date:
            raise ValueError("Attendance date is required.")

        # Get batch name
        batch_query = "SELECT batch_name FROM batches WHERE batch_id = %s"
        cursor.execute(batch_query, (batch_id,))
        batch_result = cursor.fetchone()

        if not batch_result:
            raise ValueError(f"Batch ID {batch_id} not found.")

        batch_name = batch_result[0]

        # Get attendance for this batch and date
        query = """
        SELECT s.student_id, s.student_name, a.status
        FROM attendance a
        JOIN students s ON s.student_id = a.student_id
        WHERE a.batch_id = %s AND a.attendance_date = %s
        ORDER BY a.status DESC, s.student_name
        """

        cursor.execute(query, (batch_id, attendance_date))
        rows = cursor.fetchall()

        if not rows:
            print_info(f"No attendance records found for Batch {batch_name} on {attendance_date}")
            return

        print(f"\n  Batch: {batch_name} | Date: {attendance_date}\n")
        
        headers = ["Student ID", "Student Name", "Status"]
        print_table(headers, rows)

        # Summary
        present_count = sum(1 for row in rows if row[2] == "Present")
        absent_count = len(rows) - present_count
        present_pct = (present_count / len(rows) * 100) if len(rows) > 0 else 0

        print(f"\n  Summary: {present_count} Present | {absent_count} Absent | Total: {len(rows)} ({present_pct:.1f}% Present)\n")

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