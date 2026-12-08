# Student Exam Result and Scholarship Evaluator

passing_grades = ("A+", "A", "B", "C")

full_name = input("Full Name : ").title().strip()
print("Full Name : ", full_name)

print("NOTE : The Roll Number should be of 7 numbers.")
roll_num = input("Roll Number : ")

if (len(roll_num) == 7) and (roll_num.isdigit()):
    city = input("City : ").capitalize()
    student_id = city.upper()[0:3] + roll_num[4:]
    print("Student ID : ", student_id)

    marks = []
    for subject in subject_names:
            while True:
                try:
                    mark = float(input(f"{subject}: "))

                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Invalid Mark - Enter a number from 0 to 100")
                except ValueError:
                    print("Invalid Mark - Enter a number")
    marks.append(float(input("Mathematics : ")))
    marks.append(float(input("English : ")))
    marks.append(float(input("Science : ")))

    print("Marks : ", marks)
    print("Lowest Score : ", min(marks))
    print("Highest Score : ", max(marks))

    total_marks = sum(marks)
    average = total_marks / len(marks)
    print("Total Marks : ", total_marks)
    print("Average : ", average)

    if average >= 90:
        student_grade = "A+"
    elif average >= 80:
        student_grade = "A"
    elif average >= 70:
        student_grade = "B"
    elif average >= 60:
        student_grade = "C"
    else:
        student_grade = "F"
    
    print("Grade : ", student_grade)

    if student_grade in passing_grades and min(marks) >= 75:
        if average >= 90:
            print("Eligible for 100% scholarship")
        else:
            print("Eligible for 50% scholarship")
    else:
        print("Not Eligible for scholarship")

else:
    print("Invalid Roll Number - Must be 7 digits")
