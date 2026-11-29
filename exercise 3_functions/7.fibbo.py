'''Write a recursive function fibonacci_recursive(n) to find the nth term of the Fibonacci sequence.'''
def fibonacci_recursive(n):
    if (n==0):
        return 0
    elif (n==1):
        return 1
    else:
        return (fibonacci_recursive(n-1)+fibonacci_recursive(n-2))
inp=int(input("Enter the term nummber to be found: "))
ans=fibonacci_recursive(inp)
print(ans)
    
