"""Write a Python program to read 10 integers from the user and store them in a list. Write separate user
defined functions to display the list, find the smallest element, find the largest element, and search 
for an element. Ask the user to enter an element to search for and display its position if it is present 
in the list; otherwise, display an appropriate message. Do not use built-in functions  
"""
def make_list():
    l=[]
    for i in range(1,11):
        a=int(input("Enter value",i,": "))
        l.append(a)
    return l

def disp_list(l):
    print(l)

def smallest(l):
    n=1000000
    for i in l:
        if i<n:
            n=i
    print("smallest: ",n)
    return

def largest(l):
    n=-1
    for i in l:
        if i>n:
            n=i
    print("largest: ",n)
    return

def find_ele(l):
    v=int(input("Enter the value to be found: "))
    for i in range(len(l)):
        if l[i]==v:
            print("value found in index", i)
    
#function calls
my_list = make_list()
disp_list(my_list)
smallest(my_list)
largest(my_list)
find_ele(my_list)