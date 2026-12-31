speed=int(input("speed batao : "))

if speed > 80:
    print("Overspeed")

elif speed >= 40 and speed <= 80 :
    print("Normal Speed")

else:
    print("Slow")



DTC = input("DTC Batao : ")

if DTC[0].upper() == "P":
    print("Powertrain")

elif DTC[0].upper() == "B":
    print("Body")

elif DTC[0].upper() == "C":
    print("Chassis")

elif DTC[0].upper() == "U":
    print("Network")

else:
    print("Galat DTC")
