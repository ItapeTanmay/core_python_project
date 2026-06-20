from database.db import *
from models.faculty import *
from mysql.connector import Error
from utils.formatting import *


def add_faculty():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        faculty_name = input("enter faculty name: ").strip()
        mobile = input("enter mobile no: ").strip()
        email = input("enter email id: ").strip()
        skill = input("enter skills: ").strip().lower()
        joining_date = input("enter joining date(yyyy-mm-dd): ").strip()

        if not faculty_name or not mobile or not email or not skill or not joining_date:
            raise ValueError("All fields are required. No field can be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format.")

        f = faculty(faculty_name, mobile, email, skill, joining_date)

        query = "INSERT INTO faculty(faculty_name,mobile,email,skill,joining_date)values(%s,%s,%s,%s,%s)"
        values = (f.faculty_name, f.mobile, f.email, f.skill, f.joining_date)
        cursor.execute(query, values)
        conn.commit()
        print("Faculty added")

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


def view_faculty():
    conn = get_connection()
    if not conn:
        print_error("Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        print_header("View All Faculty")
        cursor.execute("""
        SELECT faculty_id, faculty_name, mobile, email, skill, joining_date
        FROM faculty
        ORDER BY faculty_id
        """)
        rows = cursor.fetchall()

        if not rows:
            print_error("No faculty found in the database.")
            return

        headers = ["Faculty ID", "Faculty Name", "Mobile", "Email", "Skill", "Joining Date"]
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


def delete_faculty():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT * from faculty")
        rows = cursor.fetchall()

        if not rows:
            raise ValueError("No faculty found in the database.")

        for row in rows:
            print(f"faculty id: {row[0]}\nfaculty name: {row[1]}\nmobile number: {row[2]}\nfaculty email id: {row[3]}\nfaculty skills: {row[4]}\nfaculty joining date: {row[5]}")
            print("-----------------------------------------------------")

        try:
            faculty_id = int(input("enter faculty id"))
        except ValueError:
            raise ValueError("Faculty ID must be a number.")

        query = "DELETE from faculty where faculty_id = %s"
        values = (faculty_id,)

        cursor.execute(query, values)
        
        if cursor.rowcount == 0:
            raise ValueError(f"No faculty found with ID: {faculty_id}")

        conn.commit()
        print("Faculty is deleted")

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


def view_faculty_batches():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        while True:
            try:
                faculty_id = int(input("Enter faculty id: "))
                break
            except ValueError:
                print("Enter valid number")
                continue

        query = "SELECT batch_id from batches where faculty_id=%s"
        values = (faculty_id,)

        cursor.execute(query, values)
        rows = cursor.fetchall()

        if not rows:
            print(f"No batches assigned to faculty id: {faculty_id}")
        else:
            for row in rows:
                print(f"batch no: {row[0]}")

    except Error as e:
        if "doesn't exist" in str(e).lower():
            print(f"Error: Table does not exist. {e}")
        else:
            print(f"Database error: {e}")

    finally:
        cursor.close()
        conn.close()


def update_faculty():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        try:
            faculty_id = int(input("enter faculty id: "))
        except ValueError:
            raise ValueError("Faculty ID must be a number.")

        faculty_name = input("Enter new faculty name: ").strip()
        mobile = input("enter new mobile: ").strip()
        email = input("New email: ").strip()
        skill = input("enter skills of faculty: ").strip()
        joining_date = input("New joining date: ").strip()

        if not faculty_name or not mobile or not email or not skill or not joining_date:
            raise ValueError("All fields are required. No field can be empty.")

        if not mobile.isdigit():
            raise ValueError("Mobile number must contain digits only.")

        if "@" not in email or "." not in email:
            raise ValueError("Invalid email format.")

        f = faculty(faculty_name, mobile, email, skill, joining_date)

        query = "UPDATE faculty SET faculty_name=%s, mobile=%s, email=%s, skill=%s, joining_date = %s  WHERE faculty_id=%s"   
        value = (f.faculty_name, f.mobile, f.email, f.skill, f.joining_date, faculty_id)

        cursor.execute(query, value)
        
        if cursor.rowcount == 0:
            raise ValueError(f"No faculty found with ID: {faculty_id}")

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


def search_faculty():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()

    try:
        while True:
            try:
                choice = int(input("1.Search faculty by id\n2.Search faculty by subject\nEnter your choice: "))
                if choice not in [1, 2]:
                    raise ValueError("Choice must be 1 or 2.")
                break
            except ValueError as e:
                if "invalid literal" in str(e).lower():
                    print("enter valid number")
                else:
                    print(str(e))
                continue
        
        if choice == 1:
            try:
                faculty_id = int(input("Enter faculty id: "))
            except ValueError:
                raise ValueError("Faculty ID must be a number.")

            query = "select faculty_id,faculty_name,mobile,email,skill from faculty where faculty_id = %s"
            values = (faculty_id,)
            cursor.execute(query, values)
            rows = cursor.fetchone()
            if rows:
                print("--------------------")
                print(f"faculty id: {rows[0]}")
                print(f"faculty name: {rows[1]}")
                print(f"faculty mobile: {rows[2]}")
                print(f"faculty email: {rows[3]}")
                print(f"faculty skills: {rows[4]}")
                print("--------------------")
            else:
                print(f"No faculty with id :{faculty_id} is present")

        elif choice == 2:
            skill = input("enter faculty skills: ").strip().lower()
            if not skill:
                raise ValueError("Skill cannot be empty.")

            query = "select * from faculty where skill = %s"
            values = (skill,)
            cursor.execute(query, values)
            rows = cursor.fetchall()

            if not rows:
                print(f"No faculty found with skill: {skill}")
            else:
                for row in rows:
                    print("--------------------")
                    print(f"faculty id: {row[0]}")
                    print(f"faculty name: {row[1]}")
                    print(f"faculty mobile: {row[2]}")
                    print(f"faculty email: {row[3]}")
                    print(f"faculty skills: {row[4]}")
                    print("--------------------")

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
        print("enter valid choice!!!")

    cursor.close()
    conn.close()

        

    
