from database.db import *
from services.student_services import *
from services.course_services import *
from services.batch_services import *
from services.faculty_services import *
from services.attendence_services import *
from services.certificates_services import *
from services.followup_services import *
from services.fees_services import *
from services.fees_transaction_services import *
from services.users_services import *



# login()


print("Welcome to Institute Management System!\n")
print("\n1.Create new User\n2.Login")

while True:
    try:
        ch = int(input("Enter your choice: "))
    except ValueError:
        print("Enter number only!!")
        continue

    match ch:
        case 1:
            add_user()
            break
        case 2:
            login()
            break
        case _:
            print("enter valid number")
            continue