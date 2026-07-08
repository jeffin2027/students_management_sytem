import csv
import os
FILE_NAME= "students.csv"
def initialize_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME,"w",newline="")as file:
            writer=csv.writer(file)
            writer.writerow(["ID","NAME","COURSE","EMAIL"])
def add_students():
    student_id=input("enter student id:")
    if not student_id.isdigit():
        print("id must be numeric")
        return
    name=input("enter student name: ")
    if name=="":
        print("name cannot be empty")
        return
    course=input("enter course: ")
    email=input("enter email_id: ")
    if "@" not in email:
        print("invalid email")
        return
    with open(FILE_NAME,"r")as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            if not row:
                continue
            if row[0] == student_id:
                print("student id already exists")
                return
    with open(FILE_NAME,"a",newline="")as file:
        writer = csv.writer(file)
        writer.writerow([student_id,name,course,email])
        print("student added succesfully")
        print("====================================================")
def search_student():
    student_id=input("enter student_id:")
    with open(FILE_NAME,"r")as file:
        reader=csv.reader(file)
        next(reader)
        found=False
        for row in reader:
            if not row:
                continue
            if row[0]==student_id:
                print("\nstudent found")
                print("-------------------------------------")
                print("ID:",row[0])
                print("NAME:",row[1])
                print("COURSE:",row[2])
                print("EMAIL:",row[3])
                found=True
        if not found:
            print("student not found")
def delete_student():
    student_id=input("enter student id to delete:")
    rows=[]
    deleted=False
    with open(FILE_NAME,"r")as file:
        reader=csv.reader(file)
        for row in reader:
            if len(row)==0:
                continue
            if row[0]!=student_id:
                rows.append(row)
            else:
                deleted=True
    with open(FILE_NAME,"w")as file:
        writer=csv.writer(file)
        writer.writerows(rows)
        if deleted:
            print("student deleted successfully")
        else:
            print("student not found")
def view_student():
    with open(FILE_NAME,"r")as file:
        reader=csv.reader(file)
        print("\nall students")
        print("---------------------------------------------------------------------------")
        for row in reader:
            print(row)
def menu():
    print("\n========================================================================")
    print("student management system")
    print("--------------------------------------------------------------------------------")
    print("1.Add student")
    print("2.Search student")
    print("3.Delete student")
    print("4.View all students")
    print("5.exit")
menu()
def main():
    initialize_csv()
    while True:
        choice=input("enter your choice: ")
        if choice=="1":
            add_students()
        elif choice=="2":
            search_student()
        elif choice=="3":
            delete_student()
        elif choice=="4":
            view_student()
        elif choice=="5":
            print("thank you")
            break
        else:
            print("invalid choice")
main()

        

    