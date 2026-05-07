#Calculate the total marks of all subjects
def total_marks(marks):
    total = 0
    for m in marks:
        total = total + m
    return total

#Calculate the average marks
def average_marks(total, count):
    average = total / count
    return average

#Determine the student's grade based on average marks
def find_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

#Main program starts here
print("=== Student Marks System ===")
name = input("Enter student your name: ")
num= int(input("Enter number of subjects: "))

marks =[]

for i in range(num):
    x = float(input("Enter marks for subject " + str(i+1) + ": "))
    marks.append(x)
total = total_marks(marks)
average = average_marks(total, num)
grade = find_grade(average)

print("\n----- Results -----")
print("Name:", name)
print("Total:", total)
print("Average:", round(average, 2))
print("Grade:", grade)