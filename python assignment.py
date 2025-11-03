# NAME - SANJHAL JAIN
# ENROLLMENT NO. - 2502140108

# Company information stored in a tuple
company_info = ("Courier Express", "Contact: 555-1234")

# List of couriers (sample records)
couriers = [
    {"tracking_id": "01", "sender": "sanjhal", "recipient": "samridhi", "status": "Delivered"},
    {"tracking_id": "02", "sender": "avni", "recipient": "yuvraj", "status": "In Transit"},
    {"tracking_id": "03", "sender": "parushya", "recipient": "aamir", "status": "Out for Delivery",
     "tracking_id": "04", "sender": "harsha","recipient":"vatsalya","status":"In Transit"}
]

# Set of valid courier status options
valid_status = {"In Transit", "Out for Delivery", "Delivered"}

# Password for login
PASSWORD = "12345"


# Function to log in to the system
def login():
    print("Welcome to Courier & Delivery Tracker")
    s = input("Enter password: ")  # user enters password
    if s == PASSWORD:
        print("Login successful!\n")  # correct password
        main_menu()  # go to main menu
    else:
        print("Incorrect password.")  # wrong password


# Function to add a new courier
def add_courier():
    tracking_id = input("Enter Tracking ID: ")
    sender = input("Enter Sender Name: ")
    recipient = input("Enter Recipient Name: ")

    # Show valid options
    print("Valid Status Options:", valid_status)
    status = input("Enter Status: ")
    if status not in valid_status:
        print("Invalid status! Defaulting to 'In Transit'.")
        status = "In Transit"

    # Create a new courier record
    courier = {
        "tracking_id": tracking_id,
        "sender": sender,
        "recipient": recipient,
        "status": status
    }
    couriers.append(courier)  # add to list
    print(f"Courier with ID {tracking_id} added successfully!\n")


# Function to modify courier status
def modify_courier():
    tid = input("Enter Tracking ID to modify: ")  # ask user for ID
    for courier in couriers:
        if (courier["tracking_id"]).upper() == tid.upper():  # compare IDs (case-insensitive)
            print(f"Current Status: {courier['status']}")
            new_status = input("Enter new status: ")
            if new_status in valid_status:
                courier["status"] = new_status  # update status
                print("Status updated successfully!\n")
            else:
                print("Invalid status.\n")
            return  # exit after updating
    print("Courier not found!\n")  # if ID not found


# Function to delete a courier record
def delete_courier():
    tid = input("Enter Tracking ID to delete: ")
    for courier in couriers:
        if courier["tracking_id"] == tid:
            couriers.remove(courier)  # remove from list
            print(f"Courier {tid} deleted successfully!\n")
            return
    print("Courier not found!\n")  # if ID not found


# Function to search couriers by different options
def search_courier():
    print("1. By Tracking ID")
    print("2. By Recipient")
    print("3. By Status")
    choice = input("Choose option: ")

    # Search by tracking ID
    if choice == "1":
        tid = input("Enter Tracking ID: ")
        for c in couriers:
            if c["tracking_id"] == tid:
                print(c)
                return
        print("Courier not found.")

    # Search by recipient name
    elif choice == "2":
        name = input("Enter Recipient Name: ")
        results = [c for c in couriers if c["recipient"].lower() == name.lower()]
        if results:
            for c in results:
                print(c)
        else:
            print("No matches found.")

    # Search by status
    elif choice == "3":
        status = input("Enter Status: ")
        results = [c for c in couriers if c["status"].lower() == status.lower()]
        if results:
            for c in results:
                print(c)
        else:
            print("No couriers with that status found.")
    else:
        print("Invalid selection.\n")


# Function to show delivery reports
def display_reports():
    total = len(couriers)  # total number of couriers
    print(f"Total Deliveries: {total}")

    # Count each status type
    summary = {"In Transit": 0, "Out for Delivery": 0, "Delivered": 0}
    for c in couriers:
        if c["status"] in summary:
            summary[c["status"]] += 1

    # Print the summary counts
    for key, val in summary.items():
        print(f"{key}: {val}")

    # Show delivered items
    delivered = [c for c in couriers if c["status"] == "Delivered"]
    if delivered:
        print("\nDelivered Items:")
        for c in delivered:
            print(c)
    else:
        print("\nNo items have been delivered yet.\n")


# Main menu function to handle user options
def main_menu():
    while True:
        print("Main Menu")
        print("1. Add Courier")
        print("2. Modify Courier")
        print("3. Delete Courier")
        print("4. Search Courier")
        print("5. View Reports")
        print("6. Exit")
        choice = input("Enter choice: ")

        # Match user choice with function
        if choice == "1":
            add_courier()
        elif choice == "2":
            modify_courier()
        elif choice == "3":
            delete_courier()
        elif choice == "4":
            search_courier()
        elif choice == "5":
            display_reports()
        elif choice == "6":
            print("End")  # Exit the program
            break
        else:
            print("Invalid input. Try again.\n")


# Main program starts from here
if __name__ == "__main__":
    login()  # Call login function to start program
