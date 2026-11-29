'''Define a function sort_studentname() that reads student names from student.txt, sorts them 
alphabetically, and writes the sorted names to sortstudent.txt. '''

def sort_studentname():
    f=open("student.txt","r")
    f2=open("sortstudent.txt","w")
    content=f.read()
    names=content.split()
    names.sort()
    f2.write("\n".join(names))
    f2.close()
    print("new file created")

sort_studentname()

