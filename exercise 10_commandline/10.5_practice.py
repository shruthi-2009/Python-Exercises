p= { 
1001: ("Arun Kumar", 35, "Cardiology", 500), 
1002: ("Priya Sharma", 28, "Neurology", 600), 
1003: ("Karthik Raj", 45, "Orthopaedics", 400), 
1004: ("Meena Devi", 32, "Cardiology", 500), 
1005: ("Rahul Kumar", 50, "Neurology", 600) 
}
s=0 
for k,v in p.items():
    s+=v[3]
print(s)

