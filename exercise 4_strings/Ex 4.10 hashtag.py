'''Write a Python program that reads a social media post and displays all hashtags present in it. 
Input: Learning #Python and #AI at #SNUChennai 
Output: #Python #AI #SNUChennai '''
s=input("Enter the social media post: ")
words=s.split(" ")
for i in words:
    if i.startswith("#"):
        print(i)
