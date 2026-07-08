# Student Management System

## Project Description
The Student Management System is a console-based Python application that stores student records using a CSV file. It allows users to perform basic CRUD (Create, Read, Delete) operations.

## Features
- Add Student
- Search Student
- Delete Student
- View All Students
- Stores data permanently in a CSV file
- Input validation for Student ID and Email

## Technologies Used
- Python 3.x
- CSV Module
- OS Module

## Project Structure

```
student_management_system/
│
├── student_manager.py
├── students.csv
├── README.md
└── Screenshots/
    ├── ADD_student.png
    ├── search_student.png
    ├── Delete_student.png
    └── view_student.png
```

## How to Run

1. Open the project in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python student_manager.py
```

## Menu

```
1. Add Student
2. Search Student
3. Delete Student
4. View All Students
5. Exit
```

## Sample Input

```
Student ID : 101
Name       : Jeffin
Course     : CSE
Email      : jeffin@gmail.com
```

## Sample Output

```
Student Added Successfully
```

## CSV Format

```
ID,NAME,COURSE,EMAIL
101,Jeffin,CSE,jeffin@gmail.com
102,Sai,ECE,sai@gmail.com
```

## Author

**Jeffin Spurgeon**

B.Tech Computer Science Engineering