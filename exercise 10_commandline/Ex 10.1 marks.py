import sys

#a)Accepting details
name=sys.argv[1]
roll=sys.argv[2]
m1 = int(sys.argv[3])
m2 = int(sys.argv[4])
m3 = int(sys.argv[5])

#total and avg mark
total=m1+m2+m3
avg=total/3

#pass or fail
if m1 >= 40 and m2 >= 40 and m3 >= 40:
    result = "PASS"
else:
    result = "FAIL"

#grades
if avg >= 90:
    grade = "A"
elif avg >= 75:
    grade = "B"
elif avg >= 60:
    grade = "C"
elif avg >= 40:
    grade = "D"
else:
    grade = "F"

# Display student details
print("Student Name  :", name)
print("Register No   :", roll)
print("Subject 1     :", m1)
print("Subject 2     :", m2)
print("Subject 3     :", m3)
print("--------------------------------")
print("Total Marks   :", total)
print("Average Marks :", round(avg, 2))
print("Result        :", result)
print("Grade         :", grade)

