def decimal_to_binary(n): 
    if n > 1: 
        decimal_to_binary(n // 2) 
    print(n % 2, end="") 
 
val = int(input("Enter a positive decimal integer: ")) 
print("Binary representation: ", end="") 
decimal_to_binary(val) 
print()
