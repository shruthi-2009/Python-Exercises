import pandas as pd 

data = { 
    'Consumer_ID': [101, 102, 103, 104, 105, 106, 106, 107], 
    'Consumer_Name': ['Arun', 'Priya', 'Kumar', 'Divya', 
                      'Rahul', 'Meena', 'Meena', 'Suresh'], 
    'Area': ['Adyar', 'Velachery', 'Tambaram', 'Adyar', 
             'Velachery', 'Tambaram', 'Tambaram', 'Adyar'], 
    'Units_Consumed': [250, None, 180, 320, None, 210, 210, 280], 
    'Bill_Amount': [1250, 900, None, 1600, 1100, None, None, 1400], 
    'Billing_Month': ['January', 'January', 'January', 'January', 
                      'February', 'February', 'February', 'February'] 
} 
df = pd.DataFrame(data)

# a) Update the electricity consumption of consumer 103 to 200 units.
df.loc[df['Consumer_ID'] == 103, "Units_Consumed"] = 200

# b) Insert a new column named Revised_Bill and calculate the revised bill by adding a 5% additional charge to the existing Bill_Amount.
df['Revised_Bill'] = df['Bill_Amount'] * 1.05

# c) Add a new consumer record with the following details: Consumer_ID – 108; Consumer_Name – Lakshmi; Area – Velachery; Units_Consumed – 300; Bill_Amount – 1500; Billing_Month – February.
df.loc[len(df)] = [108, 'Lakshmi', 'Velachery', 300, 1500, 'February', 1500 * 1.05]

# d) Update the billing month of consumer 104 from January to February.
df.loc[df['Consumer_ID'] == 104, 'Billing_Month'] = 'February'

# e) Delete the Consumer_ID column from the DataFrame.
df = df.drop(columns=['Consumer_ID'])

print(df)