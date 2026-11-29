def tuple_sort(t):
    te=()
    to=()
    for i in range(0,len(t),2):
        te=te+(t[i],)
    for i in range(1,len(t),2):
        to=to+(t[i],)
    return te,to
nt=()
tt=(10, 20, 30, 40, 50, 60, 70)
t1,t2=tuple_sort(tt)
print(t1,t2)
nt=nt+(t1,)
nt=nt+(t2,)
print(nt)
