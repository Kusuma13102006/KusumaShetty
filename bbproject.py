import datetime

# Initial blood stock (in units)
blood_inventory = {
    "A+": 10,
    "A-": 5,
    "B+": 12,
    "B-": 4,
    "O+": 15,
    "O-": 6,
    "AB+": 8,
    "AB-": 3,
}

# List to store donor details
donors = []


def display_menu():
    print("\n" + "=" * 40)
    print("    BLOOD BANK MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Register New Donor & Donate Blood")
    print("2. Request / Issue Blood")
    print("3. View Available Blood Stock")
    print("4. Search Donors by Blood Group")
    print("5. View All Registered Donors")
    print("6. Exit")
    print("=" * 40)


def donate_blood():
    print("\n--- Donor Registration ---")
    name = input("Enter Donor Name: ").strip()
    age = int(input("Enter Donor Age: "))

    # Basic eligibility check
    if age < 18 or age > 65:
        print("Sorry, donors must be between 18 and 65 years old.")
        return

    blood_group = (
        input("Enter Blood Group (A+, A-, B+, B-, O+, O-, AB+, AB-): ")
        .strip()
        .upper()
    )
    if blood_group not in blood_inventory:
        print("Invalid blood group entered!")
        return

    contact = input("Enter Contact Number: ").strip()
    units = int(input("Enter Units Donated (usually 1): "))

    # Update inventory and save donor record
    blood_inventory[blood_group] += units
    donor_record = {
        "name": name,
        "age": age,
        "blood_group": blood_group,
        "contact": contact,
        "units": units,
        "date": datetime.date.today().strftime("%Y-%m-%d"),
    }
    donors.append(donor_record)
    print(
        f"\nSuccess! {units} unit(s) of {blood_group} added to stock. Thank you, {name}!"
    )


def request_blood():
    print("\n--- Blood Request ---")
    patient_name = input("Enter Patient/Hospital Name: ").strip()
    blood_group = input("Enter Required Blood Group: ").strip().upper()

    if blood_group not in blood_inventory:
        print("Invalid blood group entered!")
        return

    units_needed = int(input("Enter Number of Units Required: "))

    if blood_inventory[blood_group] >= units_needed:
        blood_inventory[blood_group] -= units_needed
        print(
            f"\nApproved! {units_needed} unit(s) of {blood_group} issued to {patient_name}."
        )
        print(
            f"Remaining {blood_group} stock: {blood_inventory[blood_group]} units."
        )
    else:
        print(
            f"\nInsufficient stock! Only {blood_inventory[blood_group]} unit(s) of {blood_group} available."
        )


def view_inventory():
    print("\n--- Current Blood Inventory ---")
    print(f"{'Blood Group':<15} | {'Available Units':<15}")
    print("-" * 33)
    for group, units in blood_inventory.items():
        print(f"{group:<15} | {units:<15}")


def search_donors():
    print("\n--- Search Donors ---")
    search_group = (
        input("Enter Blood Group to search for: ").strip().upper()
    )
    found = [d for d in donors if d["blood_group"] == search_group]

    if not found:
        print(f"No registered donors found with blood group {search_group}.")
    else:
        print(f"\nDonors with blood group {search_group}:")
        for d in found:
            print(
                f"- {d['name']} (Age: {d['age']}, Contact: {d['contact']}, Last Donated: {d['date']})"
            )


def view_all_donors():
    print("\n--- All Registered Donors ---")
    if not donors:
        print("No donors registered in this session yet.")
        return
    for idx, d in enumerate(donors, start=1):
        print(
            f"{idx}. {d['name']} | Group: {d['blood_group']} | Contact: {d['contact']} | Units: {d['units']} | Date: {d['date']}"
        )


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            donate_blood()
        elif choice == "2":
            request_blood()
        elif choice == "3":
            view_inventory()
        elif choice == "4":
            search_donors()
        elif choice == "5":
            view_all_donors()
        elif choice == "6":
            print("Exiting Blood Bank Management System. Stay healthy!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Run the application
if __name__ == "__main__":
    main()
