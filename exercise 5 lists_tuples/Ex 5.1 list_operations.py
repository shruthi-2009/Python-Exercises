l = [i for i in range(1, 21) if i % 2 == 0 or i % 3 == 0]

# a) complete list
print("a) List:", l)

# b) first and last elements
print("b) First:", l[0], "Last:", l[-1])

# c) first three elements
print("c) First three:", l[:3])

# d) check presence
n = int(input("d) Enter a number to search: "))
if n in l:
    print(n, "is present in the list")
else:
    print(n, "is not present in the list")

# e) position of a number
n = int(input("e) Enter a number to find its position: "))
if n in l:
    print("Index:", l.index(n), "| Position:", l.index(n) + 1)
else:
    print(n, "is not in the list")

# f) add 18
l.append(18)
print("f) After adding 18:", l)

# g) insert 12 at second position
l.insert(1, 12)
print("g) After inserting 12 at second position:", l)

# h) count of 12
print("h) Count of 12:", l.count(12))

# i) remove one occurrence of 12
l.remove(12)
print("i) After removing one 12:", l)

# j) remove last element
removed = l.pop()
print("j) Removed element:", removed, "| List:", l)

# k) reverse
l.reverse()
print("k) Reversed:", l)

# l) ascending order
l.sort()
print("l) Ascending:", l)

# m) descending order
print("m) Descending:", sorted(l, reverse=True))

# n) smallest
print("n) Smallest:", min(l))

# o) largest
print("o) Largest:", max(l))

# p) total
print("p) Total:", sum(l))

# q) average
print("q) Average:", round(sum(l) / len(l), 2))

# r) number of elements
print("r) Total elements:", len(l))