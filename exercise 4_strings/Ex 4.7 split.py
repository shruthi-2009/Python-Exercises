'''Write a Python program to read a sentence and find: 
• Number of words  
• Longest word in the sentence  
Use appropriate built-in string methods. '''
s=input("Enter a string: ")
words=s.split()
c=len(words)
m=0
longword=""
for i in words:
    n=len(i)
    if n>m:
        m=n
        longword=i
print("Number of words= ",c)
print("Longest word= ",longword)
