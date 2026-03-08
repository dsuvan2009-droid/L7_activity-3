print("Select your ride:")
print("1. Bike")
print("2. Car")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("Which type of bike do you want?")
    print("1. Mountain Bike")
    print("2. Road Bike")
    bike_choice = int(input("Enter your choice: "))
    if bike_choice == 1:
        print("You have selected a Mountain Bike.")
    elif bike_choice == 2:
        print("You have selected a Road Bike.")
    else:
        print("Invalid choice.")
elif choice == 2:
    print("Which type of car do you want?")
    print("1. Sedan")
    print("2. SUV")
    car_choice = int(input("Enter your choice: "))
    if car_choice == 1:
        print("You have selected a Sedan.")
    elif car_choice == 2:
        print("You have selected an SUV.")
    else:
        print("Invalid choice.")
else:
    print("Invalid choice.")