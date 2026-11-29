"""Course Registration Code Validation and Processing 
A university course registration system uses course codes in the following format: 
25IT1731 
where the first two digits represent the year/batch, the next two characters represent the department 
code, and the last four digits represent the course number. 
Write a Python program to read a course code from the user and perform the following operations: 
1. Remove any leading and trailing spaces from the input. 
2. Convert the course code to uppercase. 
3. Validate the course code based on the following conditions: 
"""
roll="25IT1731"
roll.strip()
roll=roll.upper()
if roll[0:2]=="25":
    if(roll[2:4] in ["IT","CS","EC"]):
        print("VAlid rollno")
    
