print("-------------Welcome to the School Management System-------------")
class Student:
    def __init__(self,name,roll_number,class_name,gender,student_type,fee_status,marks,marital_status):
        self.name=name
        self.roll_number = roll_number
        self.class_name = class_name
        self.gender = gender
        self.student_type = student_type
        self.fee_status = fee_status
        self.marks = marks
        self.marital_status = marital_status
    def student_info(self):
        print("-------------Student Information-------------")
        print(f"Name : {self.name}")
        print(f"Roll Number : {self.roll_number}")
        print(f"Class : {self.class_name}")
        print(f"Gender : {self.gender}")
        print(f"Student Type : {self.student_type}")
        print(f"Fee Status : {self.fee_status}")
        print(f"Marks : {self.marks}")
        print(f"Marital Status : {self.marital_status}")
    def Scholarship(self):
        print("-------------Scholarship Eligibility-------------")
        if self.marks >= 90:
            print(f"Congratulations {self.name}! Your 80 percent fee has been free.")
        elif self.marks >= 80:
            print(f"Congratulations {self.name}! Your 50 percent fee has been free.")
        elif self.marks >= 70:
            print(f"Congratulations {self.name}! Your 30 percent fee has been free.")
        else:
            print(f"{self.name} Sorry! You are not eligible for Scholarship.")
    
class School(Student):
    def __init__(self):
        self.students = []
    def Add_Students(self):
        print("-------------Add Student-------------")
        name = input("Enter the name of student : ")
        roll_number = int(input("Enter the roll number of student : "))
        class_name = input("Enter the name of class : ")
        gender = input("Enter your gender : ")
        student_type = input("Enter the type of student (Old or New) : ")
        fee_status = input("Enter the status of fee (Paid or Unpaid) : ")
        marks = int(input("Enter your marks : "))
        marital_status = input("Enter your marital status (Married or Unmarried) : ")
        student = Student(name,roll_number,class_name,gender,student_type,fee_status,marks,marital_status)
        self.students.append(student)
        print("Student added successfully!")
    def Show_All_Students(self):
        print("-------------All Students Information-------------")
        if not self.students:
            print("No students Found.")
        else:
            for student in self.students:
                student.student_info()
    def Search_student(self):
        print("-------------Search Student-------------")
        roll_number = int(input("Enter the roll number of student to search : "))  
        for student in self.students:
            if(student.roll_number == roll_number):
                student.student_info()
            
    def Scholarship_Eligibility(self):
        print("-------------Scholarship Eligibility-------------")
        roll_number = int(input("Enter the roll number of student for checking scholarship : "))
        for student in self.students:
            if(student.roll_number == roll_number):
                student.Scholarship()
            else:
                print("Student not found for Scholarship Eligibility.")
    def Grading_System(self):
        print("-------------Grading System-------------")
        roll_number = int(input("Enter the roll number of student : "))
        for student in self.students:
            if(student.roll_number == roll_number):
                if student.marks >= 90:
                    print(f"{student.name} Grade : A+")
                elif student.marks >= 80:
                    print(f"{student.name} Grade : A")
                elif student.marks >= 70:
                    print(f"{student.name} Grade : B")
                elif student.marks >= 60:
                    print(f"{student.name} Grade : C")
                elif student.marks >= 50:
                    print(f"{student.name} Grade : D")
                else:
                    print(f"{student.name} Grade : F")
            else:
                print("Student not found for Grading System.")
    def Lunch(self):
        print("-------------Lunch Menu-------------")
        slect = input("Enter the day for lunch menu : ").lower()
        if(slect == "Monday"):
            print("Monday. Chicken Biryani")
        elif(slect == "Tuesday"):
            print("Tuesday. Vegetable Pulao")
        elif(slect == "Wednesday"):
            print("Wednesday. Chicken Pulao")
        elif(slect == "Thursday"):
            print("Thursday. Beaf Pulao")
        elif(slect == "Friday"):
            print("Friday. Vegetable Biryani")
        else:
            print("Invalid day entered.")
school = School()
while True:
    print("1. Add Student\n")
    print("2. Show_All_Students\n")
    print("3. Search Student\n")
    print("4. Scholarship Eligibility\n")
    print("5. Grading System\n")
    print("6. Lunch Menu\n")
    print("7. Exit\n")
    choice = input("Enter your choice : ")
    if(choice == "1"):
        school.Add_Students()
    elif(choice == "2"):
        school.Show_All_Students()
    elif(choice == "3"):
        school.Search_student()
    elif(choice == "4"):
        school.Scholarship_Eligibility()
    elif(choice == "5"):
        print("Grading System")
        school.Grading_System()
    elif(choice == "6"):
        print("Lunch Menu")
        school.Lunch()
    elif(choice == "7"):
        print("Thank you for using the School Management System. Goodbye!")
        break
    else:
        print("Invalid Choice")











