def find_lcm_hcf(a, b): 
    x, y = a, b 
    while y != 0: 
        x, y = y, x % y 
    hcf = x 
    lcm = (a * b) // hcf 
    return lcm, hcf 
 
num1 = int(input("Enter first number: ")) 
num2 = int(input("Enter second number: ")) 
lcm_val, hcf_val = find_lcm_hcf(num1, num2) 
 
print("LCM:", lcm_val) 
print("HCF:", hcf_val)
