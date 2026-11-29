s=input("Enter your sentene: " )
new=""
s.strip()
words=s.split()
for i in words:
    if i=="bad":
        new+="***"+" "
    else:
        new+=i+" "
print(new)
        
    
