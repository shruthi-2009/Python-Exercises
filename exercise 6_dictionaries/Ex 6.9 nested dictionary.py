
students = { 
"101": {"Name": "Arun", "Python": {"CAT1": 80, "CAT2": 85},  "Java": {"CAT1": 75, "CAT2": 90} }, 
"102": {"Name": "Priya","Python": {"CAT1": 92, "CAT2": 95}, "Java": {"CAT1": 88, "CAT2": 91} } 
} 
#a) Display all student details.
for k,v in students.items():
    print("roll no",k)
    print("name: ",students[k]["Name"])
    print("Python marks: ",students[k]["Python"])
    print("Java marks: ",students[k]["Java"])

#b) Display the Python CAT1 mark of student 101. 
print(students["101"]["Python"]["CAT1"])

#c) Update Priya's Java CAT2 mark to 96. 
students["102"]["Java"]["CAT2"] = 96
print(students["102"]["Java"])

#d) Add a new student with registration number 103 and assessment marks.
students["103"]= {"Name": "Riya","Python": {"CAT1": 92, "CAT2": 95}, "Java": {"CAT1": 88, "CAT2": 91}}
print(students["103"])


#e) Calculate the total marks obtained by each student across all four assessments.
d={}
for k, v in students.items():
  total = sum(v["Python"].values()) + sum(v["Java"].values())
  print("Total marks of", k, "=", total)
  d[k]=total

#f) Display the student who obtained the highest total
highest_score = -1
top_reg = ""
for k, v in d.items():
  if v > highest_score:
    highest_score = v
    top_reg = k
top= students[top_reg]["Name"]
print("name:",top)
        

