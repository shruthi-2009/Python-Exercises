'''Write a Python program to read a string and replace every occurrence of character a with * without 
using the built-in replace() method. 
Input: banana 
Output: b*n*n* '''
s="banana"
news=""
for i in range(0,len(s)):
    if s[i]=="a":
        news=news+s[:i]+"*"+s[i+1]
print (s)
        
    
    
    
