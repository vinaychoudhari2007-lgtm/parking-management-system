# Parking Management System

TOTAL_SLOTS = 5
parked_vehicles = {}

# Function to park vehicle
def park_vehicle():
    if len(parked_vehicles) >= TOTAL_SLOTS:
        print("Parking is full!")
    else:
        vehicle = input("Enter vehicle number: ")

        if vehicle in parked_vehicles:
            print("Vehicle is already parked.")
        else:
            parked_vehicles[vehicle] = True
            print("Vehicle parked successfully!")

# Function to remove vehicle
def remove_vehicle():
    vehicle = input("Enter vehicle number to remove: ")

    if vehicle in parked_vehicles:
        del parked_vehicles[vehicle]
        print("Vehicle removed successfully!")
    else:
        print("Vehicle not found.")

# Function to view parked vehicles
def view_vehicles():
    if len(parked_vehicles) == 0:
        print("No vehicles parked.")
    else:
        print("\nParked Vehicles:")
        for vehicle in parked_vehicles:
            print(vehicle)

# Function to check parking slots
def check_slots():
    occupied = len(parked_vehicles)
    available = TOTAL_SLOTS - occupied

    print("\nTotal Slots:", TOTAL_SLOTS)
    print("Occupied Slots:", occupied)
    print("Available Slots:", available)

# Main Menu
while True:
    print("\n===== PARKING MANAGEMENT SYSTEM =====")
    print("1. Park Vehicle")
    print("2. Remove Vehicle")
    print("3. View Parked Vehicles")
    print("4. Check Available Slots")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        park_vehicle()

    elif choice == "2":
        remove_vehicle()

    elif choice == "3":
        view_vehicles()

    elif choice == "4":
        check_slots()

    elif choice == "5":
        print("Thank you for using Parking Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
