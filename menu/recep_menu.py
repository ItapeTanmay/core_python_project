from services.student_services import *
from services.followup_services import *
from services.fees_transaction_services import *


def recep_panel():
    while True:
        print("""
Receptionist Panel
1. Student Admission
2. FollowUp
3. Fees Collection
4. Search Student
5. Logout
""")
        choice = input("Enter choice: ").strip()
        
        if not choice.isdigit():
            print("Invalid choice! Please enter a number.")
            continue
        
        choice = int(choice)
        
        if choice == 1:
            add_students()
        elif choice == 2:
            create_followup()
        elif choice == 3:
            add_fee_transaction()
        elif choice == 4:
            search_student()
        elif choice == 5:
            print("logout from IMS!")
            break
        else:
            print("Invalid choice!")
