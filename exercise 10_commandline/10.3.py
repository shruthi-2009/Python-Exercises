# Member Records Management System

# Initial data: List of tuples (Member ID, Name, Games Played)
members = [
    (101, "Arun", 12),
    (102, "Priya", 8),
    (103, "Karthik", 15),
    (104, "Meena", 5),
    (105, "Rahul", 10),
]

# a) Display all member records
print("--- Member Records ---")
for m in members:
    print(m)

# b) Convert list to a dictionary: ID -> (Name, Games Played)
member_dict = {}
for mid, name, games in members:
    member_dict[mid] = (name, games)

# c) & d) Calculate and display membership fees (Rs. 100 per game)
print("\n--- Fee Structure ---")
print(f"{'Name':<10}{'Games':<8}{'Fee'}")
print("-" * 25)
for mid, (name, games) in member_dict.items():
    fee = games * 100
    print(f"{name:<10}{games:<8}Rs. {fee}")

# e) Find and display the member with the maximum games played
top_id = max(member_dict, key=lambda k: member_dict[k][1])
print("\n--- Top Player ---")
print(
    f"Member with maximum games: {member_dict[top_id][0]} "
    f"(ID: {top_id}) - {member_dict[top_id][1]} games"
)

# f) Search for a member by Member ID
print("\n--- Search Member ---")
try:
    search_id = int(input("Enter Member ID: "))
    if search_id in member_dict:
        name, games = member_dict[search_id]
        print(f"Name          : {name}")
        print(f"Games Played  : {games}")
        print(f"Membership Fee: Rs. {games * 100}")
    else:
        print("Member not found.")
except ValueError:
    print("Invalid input! Please enter a numeric Member ID.")

# g) Write member details to a text file
with open("members.txt", "w") as f:
    for mid, (name, games) in member_dict.items():
        f.write(f"{mid},{name},{games},{games * 100}\n")

# h) Read and display the contents of the file
print("\n--- Contents of members.txt ---")
with open("members.txt", "r") as f:
    for line in f:
        print(line.strip())