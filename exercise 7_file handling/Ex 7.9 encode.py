'''A text file named secret.txt contains a secret message. Write a Python program to read the contents 
of secret.txt, reverse the order of the characters in the message, and write the reversed message to a 
new file named decoded.txt. Finally, read and display the contents of decoded.txt.'''

f1=open("secret.txt","r")
f2=open("decode.txt","w")
content=f1.read()
new=content[::-1]
f2.write(new)
print("new file created")
f2.close()
f1.close()
