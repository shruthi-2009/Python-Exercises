'''Write a function convert_units(value, unit) that converts a distance value from kilometers to both 
miles and meters, returning both converted values'''
def convert_units(km,u):
    opt=int(input("Enter the option number 1.km to miles 2.km to meters "))
    if opt==1:
        convert=km/1.609344 #converting km to miles
        unit="miles"
    if opt==2:
        convert=km*1000 #converting km to meters
        unit="meters"
    return convert,unit
val=float(input("Enter the value in Kilometers: "))
dist,un= convert_units(val,"Km")
print("The converted value= ",dist," ",un)
