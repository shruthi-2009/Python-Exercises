marks = [[78, 85, 91],[62, 74, 69],[88, 92, 95],[45, 67, 58],[90, 81, 87]]
#To display each marks
rows=len(marks)
cols=len(marks[0])
for i in range(rows):
    print("The marks of student",i+1,"= ")
    for j in range(cols):
        print(marks[i][j])
#total marks and average marks
for i in range(rows):
    s=0
    for j in range (cols):
        s=s+marks[i][j]
    print("The total marks of student",i+1,"= ", s)
    print("The average marks of student",i+1,"= ", s/cols)
   
