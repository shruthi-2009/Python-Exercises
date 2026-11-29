'''Define a function display_words() that reads ebook.txt and returns a list of words containing fewer 
than four characters.'''
#function
def display_words(file):
    l=[]
    f=open(file,"r")
    content=f.read()
    words=content.split()
    for i in words:
        if len(i)<4:
            l.append(i)
    return l

#main
fname=input("Enter file name: ")
l=display_words(fname)
print(l)
