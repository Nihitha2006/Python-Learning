#Count the Number of students

numofStudents = int(input("Enter Total Students: "))

#Data Storage

studentData = []

#inserting data

for i in range(numofStudents):
  print(f"Enter the data of student {i+1}: ")
  name = input("Name: ")
  roll_no = int(input("Roll number: "))
  marks = int(input("Marks: "))

  if(marks > 95):
    grade = "A"
  elif marks > 80:
    grade = "B"
  elif marks > 60:
    grade = "C"
  elif marks > 35:
    grade = "D"
  else:
    grade = "F"

  students = {"name":name,"roll_no":roll_no,"marks":marks,"grade":grade}

  studentData.append(students)

# Data of all students
print("Students data: \n")
for i in studentData:
  print(f"{i["name"]} - Roll No: {i["roll_no"]} - Marks: {i["marks"]} - Grade: {i["grade"]}")

# Passed students
print("Passed Students data:\n")
for i in studentData:
  if i["grade"] != "F":
    print(f"{i["name"]} - Roll No: {i["roll_no"]} - Marks: {i["marks"]} - Grade: {i["grade"]}")
