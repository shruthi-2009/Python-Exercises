"""Write a Python program to check whether a given password is strong. 
A password is considered strong if it contains: 
• At least 8 characters  
• At least one uppercase letter  
• At least one lowercase letter  
• At least one digit  
• At least one special character  
Display the requirements that are missing if the password is weak."""
s=input("Enter your password: ")
u=0
l=0
d=0
sp=0
c=len(s)#total no.of charecters
for i in s:
    if (i.isupper()==True):
        u+=1
    if (i.islower()==True):
        l+=1
    if (i.isdigit()==True):
        d+=1
sp=c-(u+l+d)
if len(s)>=8:
    if u>=1:
        
        if l>=1:
            
            if d>=1:
                
                if sp>=1:
                    print("valid password")
                else:
                    print("At least one special charecter required")
            else:
                print("At least one digit required")
        else:
            print("At least one lowercase letter required")
    else:
        print("At least one uppercase letter required")
else:
    print('At least 8 characters required')
