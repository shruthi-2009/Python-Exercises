matrix = [ 
    [1, 2], 
    [3, 4], 
    [5, 6] 
] 
r=len(matrix)
c=len(matrix[0])
t=[[matrix[i][j]for i in range(r)]for j in range(c)]
for i in t:
    print(i)