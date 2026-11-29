'''Write a Python program to accept a mark from the user and perform a reverse lookup to display the 
names of all students who obtained that mark. If no student has the given mark, display an appropriate 
message'''
student_marks = { 
    "Arun": 85, 
    "Priya": 92, 
    "Kavin": 85, 
    "Meena": 78, 
    "Divya": 92, 
    "Rahul": 88 
}
stud=[]
target=int(input("Enter marks: "))
for n,m in student_marks.items():
    if m==target:
        stud.append(n)
if len(stud)>0:
    print("The student(s) are/is: ",stud)
else:
    print("No student obtained the mark")

