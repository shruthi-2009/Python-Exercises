"""Write a Python program for a university portal to validate an email address entered by a student. 
The email address should: 
• Remove leading and trailing spaces.  
• Be converted to lowercase.  
• End with one of the following domains:  
o @snuchennai.edu.in  
o @snu.edu.in"""
email=input("Enter your email: ")
email=email.strip() # Remove leading and trailing spaces.
e=email.lower() # Be converted to lowercase.
if (e.endswith("@snuchennai.edu.in"))or(e.endswith("@snu.edu.in")): 
    print("Valid email")
else:
    print("not a valid email") #End with one of the following domains
