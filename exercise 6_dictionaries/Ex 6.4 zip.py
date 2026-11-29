'''A music application stores song titles and durations in two lists: 
songs = ["Shape of You", "Believer", "Perfect", "Memories"] 
duration = [4.2, 3.4, 4.4, 3.1] '''

songs = ["Shape of You", "Believer", "Perfect", "Memories"] 
duration = [4.2, 3.4, 4.4, 3.1]

#a) Combine the lists into a dictionary using zip().
music=dict(zip(songs,duration))

#b) Display each song and its duration.
for k,v in music.items():
    print(k,":",v)

# c) Find the longest song.
high=0
name=""
for k,v in music.items():
    if v>high:
        high=v
        name=k
print("longest song: ",name)

#d) Display songs shorter than four minutes.
print("Songs shorter than four minutes:")
for k,v in music.items():
    if v<4:
        print(k)


#e) Calculate the total playlist duration.
total=0
for i in music.values():
    total+=i
print("Total duration: ",total)
