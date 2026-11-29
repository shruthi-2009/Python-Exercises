accounts = { 
    "1001": {"name": "Arun", "balance": 5000}, 
    "1002": {"name": "Priya", "balance": 8000}, 
    "1003": {"name": "Kumar", "balance": 3000}}
#a) Accept an account number and display the account holder's name and balance.
num=input("Enter the account number: ")
for k,v in accounts[num].items():
    print(k,":",v)
else:
    print("Account number doesn't exist")

#b) Deposit an amount into an account after checking that the amount is positive.
amt=int(input("Enter the amount to deposit: "))
if amt>0:
    accounts[num]["balance"]=accounts[num]["balance"]+amt
print(accounts[num])

#c) Withdraw an amount only if sufficient balance is available.
amt1=int(input("Enter the amount to withdraw: "))
if amt1<accounts[num]["balance"]:
    accounts[num]["balance"]=accounts[num]["balance"]-amt1
print(accounts[num])

#d) Display all account holders and their current balances.
for k,v in accounts.items():
    print("Account number: ",k)
    print("Name:",accounts[k]["name"])
    print("Balance: ",accounts[k]["balance"])

#e) Calculate the total amount maintained across all bank accounts
summ=0
for k in accounts:
    summ+= accounts[k]["balance"]
print(summ)
    
