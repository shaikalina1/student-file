# Initialize an empty list to store multiple student records
student_records = []

# Ask the user for the total number of students
num_students = int(input("Enter the number of students: "))

# Loop to accept data for each student
for i in range(num_students):
    print(f"\n--- Enter details for Student {i + 1} ---")
    
    # 1. Accept Serial Number (sno)
    sno = int(input("Enter Serial Number (sno): "))
    
    # 2. Accept Student Name (sname)
    sname = input("Enter Student Name (sname): ")
    
    # 3. Accept Marks (marks)
    marks = float(input("Enter Marks: "))
    
    # Store the gathered data into a dictionary
    student = {
        "sno": sno,
        "sname": sname,
        "marks": marks
    }
    
    # Append the dictionary to our main list
    student_records.append(student)

# Displaying the records in a formatted layout
print("\n" + "="*45)
print(f"{'S.No':<10}{'Student Name (sname)':<25}{'Marks':<10}")
print("="*45)

for student in student_records:
    print(f"{student['sno']:<10}{student['sname']:<25}{student['marks']:<10}")

print("="*45)

