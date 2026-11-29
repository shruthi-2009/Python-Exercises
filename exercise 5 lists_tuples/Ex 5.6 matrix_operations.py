"""Write a Python program to read two matrices from the user and perform matrix addition and matrix 
multiplication. Write separate user-defined functions to read a matrix, display a matrix, add two 
matrices, and multiply two matrices. Display the two input matrices and the corresponding resultant 
matrices for both addition and multiplication. The program should check whether the given 
matrices are suitable for the required operation before performing it. """

#reading a matrix
def read_matrix(r,c):
    m=[]
    for i in range(r):
        rowe=[]
        for j in range(c):
            x=int(input("Enter the element of the matrix(row wise from left to right): "))
            rowe.append(x)
        m.append(rowe)
    return m

#displaying a matrix 
def disp_matrix(m):
    for i in m:
        print(i)
    return

#adding matrices
def add_matrix(m1,m2):
    if (len(m1)==len(m2))and (len(m1[0])==len(m2[0])):
        r=len(m1)
        c=len(m1[0])
        m=[]
        for i in range(r):
            rowe=[]
            for j in range(c):
                x=m1[i][j]+m2[i][j]
                rowe.append(x)
            m.append(rowe)
    return m

#multiplying matrices
def multiply_matrix(m1,m2):
    if (len(m1[0])==len(m2)):
        r1=len(m1)
        c1=len(m1[0])
        r2=len(m2)
        c2=len(m2[0])
        m=[]
        for i in range(r1):
            rowe=[]
            for j in range(c2):
                s=0
                for k in range(c1):
                    s+=m1[i][k]+m2[k][j]
                rowe.append(s)
            m.append(rowe)
    return m
        
rows1=int(input("Enter the no.of rows: "))
cols1=int(input("Enter the no.of columns: "))
a=read_matrix(rows1,cols1)
rows2=int(input("Enter the no.of rows: "))
cols2=int(input("Enter the no.of columns: "))
b=read_matrix(rows2,cols2)
c=add_matrix(a,b)
m=multiply_matrix(a,b)
print("The sum of the matrices: ")
disp_matrix(c)
print("The product of the matrices: ")
disp_matrix(m)
