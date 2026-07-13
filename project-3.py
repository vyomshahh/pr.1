print("------------Welcome to Student Management System------------")
students=[
    {
        "ID": 101,
        "Name": "Vyom",
        "Age": "18",
        "Grade": "A+",
        "Subjects": "Python",
        "DOB": "2008-07-01"

    },
    {
        "ID": 102,
        "Name": "Vivek",
        "Age": "18",
        "Grade": "A",
        "Subjects": "Python",
        "DOB": "2008-01-07"

    },
    {
        "ID": 103,
        "Name": "Dron",
        "Age": "16",
        "Grade": "A",
        "Subjects": "Python",
        "DOB": "2010-07-01"

    },
    {
        "ID": 104,
        "Name": "Deep",
        "Age": "18",
        "Grade": "B",
        "Subjects": "Python",
        "DOB": "2008-07-01"

    }
]
while True:
    print("Select an option:")
    print("1. Add a new student")
    print("2. View all students")
    print("3. Update student details")
    print("4. Delete a student")
    print("5. Subjects Offered")
    print("6. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        s = {}
        sid=()
        dob=()
        s["ID"]=int(input("Enter student ID: "))
        sid=sid+(s["ID"],)
        s["Subjects"]=input("Enter student subjects (comma-separated): ")
        s["DOB"]=input("Enter student date of birth (YYYY-MM-DD): ")
        dob=dob+(s["DOB"],)
        s["Name"]=input("Enter student name: ")
        s["Age"]=input("Enter student age: ")
        s["Grade"]=input("Enter student grade: ")
          
        students.append(s)
        print("Student added successfully!")
        

    elif choice == 2:
        print("------------------------")
        for s in students:
            print(f"ID: {s['ID']}, Name: {s['Name']}, Age: {s['Age']}, Grade: {s['Grade']}, Subjects: {s['Subjects']}, DOB: {s['DOB']}")
            print("------------------------")
    elif choice == 3:
        student_id=False
        student_id = int(input("Enter the ID of the student to update: "))
        for s in students:
            if s["ID"] == student_id:
                s["Name"] = input("Enter new name: ")
                s["Age"] = input("Enter new age: ")
                s["Grade"] = input("Enter new grade: ")
                s["Subjects"] = input("Enter new subjects (comma-separated): ")
                dob=() 
                s["DOB"] = input("Enter new date of birth (YYYY-MM-DD): ")
                dob=dob+(s["DOB"],)
                print("Student details updated successfully!")
                student_id=True
                break
        else:
            print("Student with the given ID not found.")
    elif choice == 4:
        student_id = False
        student_id = int(input("Enter the ID of the student to delete: "))
        for s in students:
            if s["ID"] == student_id:
                students.remove(s)
                print("Student deleted successfully!")
                student_id = True
                break
        else:
            print("Student with the given ID not found.")
    elif choice == 5:
        print("Subjects Offered:")
        print("-------------------------")
        for s in students:
            print(f"Name: {s['Name']}, Subjects: {s['Subjects']}")
            print("-------------------------")
    elif choice == 6:
        print("Thank you for using the Student Management System.")
        break
    else:
        print("Invalid choice. Please try again.")