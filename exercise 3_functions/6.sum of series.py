'''Write a recursive function factorial(n) to calculate the factorial of a number. Using this function, 
calculate the sum of the series: '''
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
def series (num):
    add:float =0
    for i in range(1,num+1):
        factorial=fact(i)
        add+= i/factorial
    return add
inp=int(input("Enter the value of n "))
ans= series(inp)
print ("answer= ",ans)
