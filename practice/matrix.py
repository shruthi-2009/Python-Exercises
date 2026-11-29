def matr(r,c):
    m=[]
    
    for i in range(r):
      l=[]
      for j in range(c):
        x=int(input("element"))
        l.append(x)
      m.append(l)
    return m
r=int(input("row"))
c=int(input("col"))
a=matr(r,c)
r1=int(input("row"))
c1=int(input("col"))
b=matr(r1,c1)
m1=[]
if (c==r1):
    for i in range(r):
        ele=[]
        for j in range(c):
            ele.append(a[i][j]+b[i][j])
        m1.append(ele)
    print(m1)
            
else:
    print("wrong")
    
