'''Define a function assignment_analyser() that accepts a filename and returns the total number of 
characters, words, and lines'''
def analyser(fname):
    f=open(fname,"r")
    content=f.read()
    l=len(content.splitlines())
    w=len(content.split())
    c=len(content)
    return l,w,c
f1=input("Enter a file name: ")
l,w,c= analyser(f1)
print("No.of line, words and charecters: ",l,w,c)
        
    
