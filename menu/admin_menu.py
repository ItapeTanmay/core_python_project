from services.student_services import *
from services.course_services import *
from services.batch_services import *
from services.faculty_services import *
from services.attendence_services import *
from services.certificates_services import *
from services.followup_services import *
from services.fees_services import *
from services.fees_transaction_services import *


def admin_panel():
    while True:
        print("""
Admin Panel
1. Student
2. Course
3. Batch
4. Faculty
5. Attendance
6. Fees
7. FollowUp
8. Certificate
9. Reports
10. Logout
""")
        choice = input("Enter choice: ").strip()
        if not choice.isdigit():
            print("Invalid choice! Please enter a number.")
            continue
        choice = int(choice)

        match choice:
            case 1:
                while True:
                    print("""
Student Menu
1. Add student
2. Update student
3. View students
4. Delete student
5. Search student
6. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_students()
                    elif sub_choice == 2:
                        update_student()
                    elif sub_choice == 3:
                        show_student()
                    elif sub_choice == 4:
                        delete_student()
                    elif sub_choice == 5:
                        search_student()
                    elif sub_choice == 6:
                        break
                    else:
                        print("Invalid choice!")
            case 2:
                while True:
                    print("""
Course Menu
1. Add course
2. View courses
3. Update course
4. Delete course
5. Search course by id
6. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_course()
                    elif sub_choice == 2:
                        view_course()
                    elif sub_choice == 3:
                        update_course()
                    elif sub_choice == 4:
                        delete_course()
                    elif sub_choice == 5:
                        search_course_by_id()
                    elif sub_choice == 6:
                        break
                    else:
                        print("Invalid choice!")
            case 3:
                while True:
                    print("""
Batch Menu
1. Add batch
2. View batches
3. Update batch
4. Delete batch
5. Search batch
6. View batch students
7. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_batch()
                    elif sub_choice == 2:
                        view_batch()
                    elif sub_choice == 3:
                        update_batch_details()
                    elif sub_choice == 4:
                        delete_batch()
                    elif sub_choice == 5:
                        search_batch()
                    elif sub_choice == 6:
                        view_batch_students()
                    elif sub_choice == 7:
                        break
                    else:
                        print("Invalid choice!")
            case 4:
                while True:
                    print("""
Faculty Menu
1. Add faculty
2. View faculty
3. Update faculty
4. Delete faculty
5. Search faculty
6. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_faculty()
                    elif sub_choice == 2:
                        view_faculty()
                    elif sub_choice == 3:
                        update_faculty()
                    elif sub_choice == 4:
                        delete_faculty()
                    elif sub_choice == 5:
                        search_faculty()
                    elif sub_choice == 6:
                        break
                    else:
                        print("Invalid choice!")
            case 5:
                while True:
                    print("""
Attendance Menu
1. Mark attendance
2. Update attendance
3. View attendance
4. Delete attendance
5. Search attendance
6. Attendance summary by date
7. Detailed attendance report by date
8. Attendance report by batch and date
9. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        mark_attendence()
                    elif sub_choice == 2:
                        update_attendance()
                    elif sub_choice == 3:
                        view_attendence()
                    elif sub_choice == 4:
                        delete_attendance()
                    elif sub_choice == 5:
                        search_attendance()
                    elif sub_choice == 6:
                        attendance_summary_by_date()
                    elif sub_choice == 7:
                        attendance_report_by_date_detailed()
                    elif sub_choice == 8:
                        attendance_report_by_batch_date()
                    elif sub_choice == 9:
                        break
                    else:
                        print("Invalid choice!")
            case 6:
                while True:
                    print("""
Fees Menu
1. Create fee record
2. View fees
3. Search fee record
4. Update fee record
5. Delete fee record
6. Record fee transaction
7. View fee transactions
8. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_fee_record()
                    elif sub_choice == 2:
                        view_fees()
                    elif sub_choice == 3:
                        search_fee_record()
                    elif sub_choice == 4:
                        update_fee_record()
                    elif sub_choice == 5:
                        delete_fee_record()
                    elif sub_choice == 6:
                        add_fee_transaction()
                    elif sub_choice == 7:
                        view_fee_transactions()
                    elif sub_choice == 8:
                        break
                    else:
                        print("Invalid choice!")
            case 7:
                while True:
                    print("""
FollowUp Menu
1. Create followup
2. View followups
3. Search followup
4. Update followup
5. Delete followup
6. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        create_followup()
                    elif sub_choice == 2:
                        view_followups()
                    elif sub_choice == 3:
                        search_followup()
                    elif sub_choice == 4:
                        update_followup()
                    elif sub_choice == 5:
                        delete_followup()
                    elif sub_choice == 6:
                        break
                    else:
                        print("Invalid choice!")
            case 8:
                while True:
                    print("""
Certificate Menu
1. Add certificate
2. View certificates
3. Search certificate
4. Update certificate
5. Delete certificate
6. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        add_certificate()
                    elif sub_choice == 2:
                        view_certificates()
                    elif sub_choice == 3:
                        search_certificate()
                    elif sub_choice == 4:
                        update_certificate()
                    elif sub_choice == 5:
                        delete_certificate()
                    elif sub_choice == 6:
                        break
                    else:
                        print("Invalid choice!")
            case 9:
                while True:
                    print("""
Reports Menu
1. Student report
2. Course report
3. Batch report
4. Faculty report
5. Attendance report
6. Fees report
7. FollowUp report
8. Certificate report
9. Back
""")
                    sub_choice = input("Enter choice: ").strip()
                    if not sub_choice.isdigit():
                        print("Invalid choice! Please enter a number.")
                        continue
                    sub_choice = int(sub_choice)
                    
                    if sub_choice == 1:
                        show_student()
                    elif sub_choice == 2:
                        view_course()
                    elif sub_choice == 3:
                        view_batch()
                    elif sub_choice == 4:
                        view_faculty()
                    elif sub_choice == 5:
                        view_attendence()
                    elif sub_choice == 6:
                        view_fees()
                    elif sub_choice == 7:
                        view_followups()
                    elif sub_choice == 8:
                        view_certificates()
                    elif sub_choice == 9:
                        break
                    else:
                        print("Invalid choice!")
            case 10:
                print("logout from IMS!")
                break
            case _:
                print("Invalid choice!")