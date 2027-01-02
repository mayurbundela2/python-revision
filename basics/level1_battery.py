car = input("Car ka naame : ")
volt = float(input("Car Voltage kitna bata raha hai : "))

engine = input("Engine band hai ki chalu sirf yes/no me answer dena hai : ")
status = ""



if engine == "no":
    if volt >=12.4:
        status = "Theek"
    elif volt >= 12.0:
        status = "Low"
    else:
        status = "charge karo"

elif engine == "yes":
    if volt >= 13.5 and volt <=14.8:
        status ="charging thik hai"
    else:
        status = "Alternator check karo"




print(f"{car} | {volt} | {status}")
    