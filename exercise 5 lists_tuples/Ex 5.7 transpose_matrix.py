#Transpose of a matrix
m=[ [1, 2], 
    [3, 4], 
    [5, 6] ]
rows=len(m)
cols=len(m[0])
t=[[m[i][j] for i in range(rows)]for j in range(cols)]
print(t)
