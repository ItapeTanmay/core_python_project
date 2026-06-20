from services.student_services import *
from services.attendence_services import *
from services.batch_services import *


def faculty_panel():
    while True:
        print("""
Faculty Panel
1. View Students
2. Mark Attendance
3. View Attendance
4. Attendance summary by date
5. View Batch
6. Logout
""")
        choice = input("Enter choice: ").strip()
        
        if not choice.isdigit():
            print("Invalid choice! Please enter a number.")
            continue
        
        choice = int(choice)
        
        if choice == 1:
            show_student()
        elif choice == 2:
            mark_attendence()
        elif choice == 3:
            view_attendence()
        elif choice == 4:
            attendance_summary_by_date()
        elif choice == 5:
            view_batch()
        elif choice == 6:
            print("logout from IMS!")
            break
        else:
            print("Invalid choice!")
