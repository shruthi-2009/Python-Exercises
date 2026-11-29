#Create a dictionary named student containing the details: Name – Arun, Age – 20, Department – IT, and Mark – 85.
student={}
student.update({"Name":"Arun", "Age":20, "Department":"IT","Mark":85})

#a) Display the entire dictionary.
print(student)

#b) Display the student's name and mark.
print(student["Name"])
print(student["Mark"])

#c) Access the age using its key.
print(student["Age"])

#d) Use get() to access the key "Grade". Display a suitable message if the key does not exist.
grade = student.get("Grade", "Grade key does not exist in the dictionary.")
print("Grade:", grade)
