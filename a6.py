print("=========================================")
print("           Welcome to ride builder       ")
print("=========================================")
print()

print(" step 1 : pick your vehical ")
print(" 1-Bike")
print(" 2-car")
print()

choice = int(input( "Enter 1 or 2"))
print()

if choice == 1:
    print("stap 2 : pick your bike type")
    print(" 1-scooty")
    print(" 2-Mountain bike")
    print()

    bike_type = int(input("enter 1 or 2 :"))
    print()

    if bike_type == 1:
        print("your picked : scooty")
        print("top speed   : 80 km/h")
        print("best for    : city rode")
    else:
        print(" you pick : moter bick")
        print("top speed : 40 km/h")    
        print("best for  : off rode trills")

elif choice == 2:

    print("stap 2 : pick your car type")
    print("1 sedan")
    print(" 2 SUV")
    print()

    car_type = int(input("enter 1 or 2"))
    print()

    if car_type == 1:
        print("you pickn : sedan ")
        print("seet      : 5 seet ")
        print("best for : family trip ")
    else:
        print("you pickn : SUV ")
        print("seet      : 5 seet ")
        print("best for : off_rod ")

else:
    print(" that was out of sybless!!!!!")
    print("chose 1 or 2")

print()
print("=================================")
print("   your custom ride is raady     ")
print("   enjoy the jorny!              ")
print("=================================")




        
        