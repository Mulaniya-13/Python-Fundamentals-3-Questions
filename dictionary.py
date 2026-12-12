info = {
    "Aryan":100,
    "Tinku":95,
    "Rahul":90,
    "Parshant":85,
    "Kartikay":80,
    "Abhishek":75,
    "Sumit":65,
    "Nitesh":60
}

while True:
    print("-----STUDENT RECORD MENU-----")
    print("A-Add a student")
    print("B-Update Marks")
    print("C-Search for a student")
    print("D-Display all students and marks")
    print("E-Termination of a code")

    choice = input("Enter your choice: ").upper()

    if choice == "A":
        name = input("Enter Student name: ")
        marks = int(input("Enter marks: "))

        info[name]=marks

        print("Student added Successfully!")

    elif choice == "B":
        marks= input("Enter Student name: ")

        if name in info:
            marks = int(input("Enter New marks: "))

            info[name]=marks
            print("Marks updated successfully")
        else:
            print("Student not found")

    elif choice == "C":
        name = input("enter student name: ")

        if name in info:
            print("Marks:",info[name])
        else:
            print("Student not found!")

    elif choice == "D":
        if len(info)==0:
            print("No stuents records found")
        else:
            for name,marks in info.items():
                print(name,":",marks)

    elif choice =="E":
        print("Program Terminated!")
        break

    else:
        print("Invalid Choice! Please try again.")