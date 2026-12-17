# Travel Expenses Management System

# Initial data: List of tuples (Category, Amount)
expenses = [
    ("Food", 450),
    ("Transport", 300),
    ("Accommodation", 1500),
    ("Shopping", 800),
    ("Food", 250),
    ("Transport", 200),
    ("Food", 350),
]

# a) Display all records and total expenditure
print("--- Expense Records ---")
total = 0
for category, amount in expenses:
    print(f"{category:<15} : Rs. {amount}")
    total += amount
print("-" * 30)
print(f"Total Expenditure : Rs. {total}")

# b) Create category-wise dictionary
category_total = {}
for category, amount in expenses:
    if category in category_total:
        category_total[category] += amount
    else:
        category_total[category] = amount

# c) Display category-wise expenditure and the highest category
print("\n--- Category-wise Expenditure ---")
for category, amount in category_total.items():
    print(f"{category:<15} : Rs. {amount}")

highest = max(category_total, key=category_total.get)
print(
    f"\nHighest Expenditure Category: {highest} - Rs. {category_total[highest]}"
)

# d) Search by category
print("\n--- Search Category ---")
cat = input("Enter expense category: ").strip().title()
if cat in category_total:
    print(f"Total spent on {cat} : Rs. {category_total[cat]}")
else:
    print("Category not found.")

# e) Write records and summary to file (Indentation corrected)
with open("travel_expenses.txt", "w") as f:
    f.write("Expense Records\n")
    for category, amount in expenses:
        f.write(f"{category},{amount}\n")

    f.write("\nCategory-wise Summary\n")
    for category, amount in category_total.items():
        f.write(f"{category},{amount}\n")

    f.write(f"\nTotal Expenditure,{total}\n")

# Read and display file contents (Indentation corrected)
print("\n--- Contents of travel_expenses.txt ---")
with open("travel_expenses.txt", "r") as f:
    print(f.read())
