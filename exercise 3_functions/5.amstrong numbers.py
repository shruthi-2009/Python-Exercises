def count(n):
    c=0
    while n>0:
        n=n//10
        c+=1
    return c
def arm(n):
    num=n
    c=count(n)
    s=0
    while n>0:
        d=n%10
        s+=d**c
        n=n//10
    if s==num:
        return "it is an armstrong number"
