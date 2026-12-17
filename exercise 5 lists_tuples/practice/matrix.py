def create(r,c):
    m=[]
    for i in range(r):
        mr=[]
        for j in range(c):
            e=int(input("Enter element: "))
            mr.append(e)
        m.append(mr)
    return m

def addm(a,b):
    row=len(a)
    col=len(a[0])
    m=[]
    if len(a)==len(b)and len(a[0])==len(b[0]):
        for i in range(row):
            mr=[]
            for j in range(col):
                mr.append(a[i][j]+b[i][j])
            m.append(mr)
        return m
    else:
        return "Addition not possible"

def multiplym(a,b):
    m=[]
    if len(a[0])==len(b):
        for i in range(len(a)):
            mr=[]
            for j in range(len(b[0])):
                s=0
                for k in range(len(a[0])):
                    s+=a[i][k]*b[k][j]
                mr.append(s)
            m.append(mr)
        return m
    else:
        return "not valid"
    

r=int(input("Enter row: "))
c=int(input("Enter col: "))
m1=create(r,c)
r1=int(input("Enter row: "))
c1=int(input("Enter col: "))
m2=create(r1,c1)
print(addm(m1,m2))
print(multiplym(m1,m2))