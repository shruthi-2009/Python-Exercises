'''Define a function Find_all() that accepts a filename and returns a dictionary containing the frequency 
of each word in the file. '''

def find_all(file):
    f=open(file,"r")
    c=f.read()
    c=c.lower()
    words=c.split()
    d={}
    for i in words:
        if i not in d:
            d[i]=1
        else:
            d[i]=d[i]+1
    print(d)
    return
find_all("ebook.txt")
    
