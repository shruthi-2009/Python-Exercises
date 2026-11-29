"""A document management system accepts only the following file types: .pdf,.docx.txt 
Write a Python program to read a filename and check whether it has an allowed extension."""
fname= input("Enter your file name ")
filetype= fname.endswith((".pdf",".docx",".txt"))
print("The file type is accepted: ",filetype)
