def hcf_recursive(a, b): 
    if b == 0: 
        return a 
    return hcf_recursive(b, a % b) 
 
def lcm_hcf_recursive(a, b): 
    hcf = hcf_recursive(a, b) 
    lcm = (a * b) // hcf 
    return lcm, hcf 
 
num1 = int(input("Enter first number: ")) 
num2 = int(input("Enter second number: ")) 
lcm_val, hcf_val = lcm_hcf_recursive(num1, num2) 
 
print("LCM:", lcm_val) 
print("HCF:", hcf_val)
