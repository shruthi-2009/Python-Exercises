'''Write a Python program to compress a string by replacing consecutive repeated characters with the 
character followed by the number of times it occurs. Input: aaabbccccd Output: a3b2c4d1. Do not 
use buit in functions'''
inp="aaabbccccd"
new=""
char=""
for i in inp:
    if i!=char:
        c=inp.count(i)
        new=new+i+str(c)
    char=i
print(new)
