'''Write a function statistics(*numbers) that accepts a variable number of numerical values and 
returns the total, average, maximum, and minimum, calculating each using a loop over the 
arguments directly (do not store intermediate values in a separate list). '''
def statistics(*n):
    s=0
    c=0
    for i in n:
        c+=1 #counter variable
        s+=i
    avg=s/c
    #finding the minimum
    mini=999
    for i in n:
        if i<mini:
            mini=i
    #finding the maximum
    maxi=0
    for i in n:
        if i>maxi:
            maxi=i
    return maxi,mini,s,avg
maximum,minimum,add,average=statistics(10,20,30)
print("Sum= ",add)
print("Average= ",average)
print("Min= ",minimum)
print("Max= ",maximum)

