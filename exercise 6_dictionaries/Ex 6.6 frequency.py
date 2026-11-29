'''An online shopping website wants to identify frequently occurring words in customer reviews. 
a) Count the frequency of each word.
b) Treat uppercase and lowercase versions of a word as the same. 
c) Display only the words occurring more than once.'''

review = "good product good quality excellent product good quality"
review=review.lower()
words=review.split()
d={}
for i in words:
    if i not in d:
        d[i]=1
    else:
        d[i]=d[i]+1
print("Words occuring more than once: ")
for k,v in d.items():
    if v>1:
        print(k)
        

