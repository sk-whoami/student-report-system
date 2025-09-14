'''
Build a small Python program that allows a user (teacher) to enter student names, subjects, and marks, then calculate the average and assign grades.

Requirements
Input Section
•⁠  ⁠Ask the teacher for a student’s name.
•⁠  ⁠Allow entering marks for 3–5 subjects (e.g., Math, English, Science).

Processing Section
•⁠  ⁠Calculate the student’s total marks.
•⁠  ⁠Calculate the average score.
Assign a grade based on the average:
90–100 → A
80–89 → B
70–79 → C
60–69 → D
Below 60 → F

Output Section
Display a neat report card:
Student Name
Subject Marks
Total
Average
Grade

Extra Challenge (Optional)
Allow the teacher to save the report in a text file.
Support multiple students (loop until the teacher chooses to stop). 
'''

#Part 1: Collect Information
'''Get the student's name from the teacher
Ask for marks/scores in 3-5 different subjects (like Math, English, Science
'''

#Part 2: Do the Math
'''Add up all the marks to get a total
Calculate the average score (total divided by number of subjects)
Look at the average and decide what letter grade they earned (A, B, C, D, or F)
'''
#Part 3: Show the Results
'''Create a nice-looking report that shows:
The student's name
What they scored in each subject
Their total points
Their average score
Their final letter grade
'''


'''Requirements
Input Section
•⁠  ⁠Ask the teacher for a student’s name.
•⁠  ⁠Allow entering marks for 3–5 subjects (e.g., Math, English, Science).
'''
'''
90–100 → A
80–89 → B
70–79 → C
60–69 → D
Below 60 → F
'''
def teacher_portal():
  student_name = input("Student Name : ")
  student_surname = input("Student Surname : ")
  try:
    maths = float(input("Enter Maths Mark : "))
    english = float(input("Enter English Mark : "))
    science = float(input("Enter Science Mark : "))
    geography = float(input("Enter Geography Mark : "))
  except ValueError:
    print("Icorrect Value")
  total = maths + english + science + geography
  average = total / 4
  if average >=90:
    grade = "A"
  elif average >=80:
    grade = "B"
  elif average >=70:
    grade = "C"
  elif average >=60:
    grade = "D" 
  else:
    grade = "F"
  print("Student Name :", student_name,student_surname)
  print("Maths : ",maths)
  print("English : ",english)
  print("science : ",science)
  print("Geography : ",geography)
  print("Total : ",total)
  print("Average : ",average)
  print("Grade : ", grade)
teacher_portal()
