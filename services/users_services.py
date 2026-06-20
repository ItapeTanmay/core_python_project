from database.db import *
from models.users import *
from menu.admin_menu import *
from menu.faculty_menu import *
from menu.recep_menu import *
from mysql.connector import Error

# add user
def add_user():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database.")
        return
    cursor = conn.cursor()
    
    try:
        username = input("enter your username: ").strip()
        password = input("ENter your password: ").strip()
        role = input("Enter your role(admin/faculty/receptionist): ").strip()
        
        if not username or not password or not role:
            raise ValueError("All fields are required. No field can be empty.")
        
        allowed_roles = {"admin", "faculty", "receptionist"}
        if role.lower() not in allowed_roles:
            raise ValueError(f"Role must be one of: {', '.join(allowed_roles)}")
        
        u = users(username, password, role)
        query = "insert into users(username,password,role)values(%s,%s,%s)"
        values = (u.username, u.password, u.role)
        cursor.execute(query, values)
        conn.commit()
        print("Users added")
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


# login
def login():
    conn = get_connection()
    if not conn:
        print("Error: Unable to connect to database. Cannot proceed with login.")
        return
    cursor = conn.cursor()
    
    try:
        username = input("enter your username: ").strip()
        password = input("ENter your password: ").strip()
        role = input("Enter your role(admin/faculty/receptionist): ").strip()
        
        if not username or not password or not role:
            raise ValueError("All fields are required. No field can be empty.")
        
        query = "select username,password,role from users where username=%s"
        values = (username,)
        cursor.execute(query, values)
        row = cursor.fetchone()

        if row and username == row[0] and password == row[1] and role.lower() == row[2].lower():
            print("login success")
            normalized_role = role.lower()
            if normalized_role == "admin":
                admin_panel()
            elif normalized_role == "faculty":
                faculty_panel()
            elif normalized_role == "receptionist":
                recep_panel()
            else:
                print("Invalid role. Access denied.")
        else:
            print("invalid credentials or user does not exist")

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

