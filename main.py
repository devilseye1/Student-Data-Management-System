import json
import os

class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                try:
                    return json.load(file)
                except:
                    return[]
                
        return[]
    
    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)


    # Adding Students in the System...

    def add_students(self):
        roll = input("Enter Roll Number: ")
        if self.roll_exists(roll):
            print("Roll Number already exists!\n")
            return
        
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")
        marks = []
        for i in range (1,6):
            while True:
                try:
                    mark = float(input("Enter marks for subject {i}: "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 to 100")

                except:
                    print("Invalid input! Enter Numeric value!")

        total = sum(marks)
        percentage = total/5
        grade = self.calculate_grade(percentage)


        student = {
            "roll": roll,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade,
        }

        self.students.append(student)
        self.save_students()
        print("Student's Details Added Successfully...\n")


    # Viewing Students Detail

    def view_students(self):
        if not self.students:
            print("No Students Found")
            return
        
        for student in self.students:
            print(student)
        print()

    
    # Searching a Student

    def search_students(self):
        roll = input("Enter Roll Number to Search: ")
        for student in self.students:
            if student["roll"] == roll:
                print("Student Found: ", student)
                return
        
        print("Student Not Found :( ")



    # Deleting a Student Data

    def delete_student(self):
        roll = input("Enter Roll Number to Delete a Student Data: ")

        for student in self.students:
            if student["roll"] == roll:
                self.students.remove(student)
                self.save_students()
                print("Student Data Deleted Successfully...\n")
        print("Student Not Found... :(  ")



    #Updating Student Details

    def update_student(self):
        roll = input("Enter Roll Number to Update: ")
        for student in self.students:
            if student["roll"] == roll:
                print("Leave field blank to keep old value \n")

                student["name"] = input("Enter New Name: ")
                student["age"] = input("Enter Current Age: ")
                student["course"] = input("Enter Updated Course: ")

                choice = input("Do you want to update marks? (y/n): ").lower()
                
                if choice == "y":
                    marks = []
                    for i in range (1,6):
                        while True:
                            try:
                                mark = float(input("Enter marks for subject {i}: "))
                                if 0 <= mark <= 100:
                                    marks.append(mark)
                                    break
                                else:
                                    print("Marks must be between 0 to 100")

                            except:
                                print("Invalid input! Enter Numeric value!")

                    total = sum(marks)
                    percentage = total/5
                    grade = self.calculate_grade(percentage)

                    student["marks"] = marks
                    student["total"] = total
                    student["percentage"] = percentage
                    student["grade"] = grade
            


                self.save_students()
                print("Student Details Updated Successfully...\n")
                return
            print("Student Not Found... :( \n")


    # Validating a Student

    def roll_exists(self, roll):
        for student in self.students:
            if student["roll"] == roll:
                return True
        return False

    # Calculating Percentage

    def calculate_grade(self, percentage):
        if percentage >= 90:
            return "A+"
        elif percentage >= 75:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D" 
        else:
            return "Fail"    



    # Creating a Menu for all the Operations...

def main():
    manager = StudentManager()

    while True:
        print("===== Student Management System =====")
        print('''
                  1. Add Student
                  2. View Students
                  3. Search Student
                  4. Update Student
                  5. Delete Student
                  6. Exit
                  ''')
        choice = input("Enter Choice: ")

        if choice == "1":
            manager.add_students()

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            manager.search_students()

        elif choice == "4":
            manager.update_student()

        elif choice == "5":
            manager.delete_student()

        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid Choice! \n")

    
if __name__ == "__main__":
    main()


        

    



