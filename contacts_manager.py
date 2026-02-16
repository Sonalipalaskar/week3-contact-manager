import json
import os
import re
import csv
from datetime import datetime, timedelta

DATA_FILE = "contacts_data.json"
AVAILABLE_GROUPS = ["Friends", "Work", "Family", "Other"]


# =====================================
# Validation & Helper Functions
# =====================================

def validate_name(name):
    name = name.strip().title()
    if not name or not all(x.isalpha() or x.isspace() for x in name):
        print("❌ Invalid name. Only alphabets allowed.")
        return None
    return name


def validate_phone(phone):
    """Clean and validate exactly 10-digit mobile number"""
    cleaned = re.sub(r"\D", "", phone)

    if len(cleaned) != 10:
        print("❌ Mobile number must contain exactly 10 digits.")
        return None

    return cleaned


def validate_group(group):
    group = group.strip().title()

    if group not in AVAILABLE_GROUPS:
        print("❌ Invalid group.")
        print("Available groups:", ", ".join(AVAILABLE_GROUPS))
        return None

    return group


# =====================================
# File Operations
# =====================================

def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print("✅ Contacts saved to contacts_data.json")


def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    else:
        print("✅ No existing contacts file found. Starting fresh.")
        return {}


# =====================================
# CRUD Operations
# =====================================

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    name = validate_name(input("Enter contact name: "))
    if not name:
        return

    if name in contacts:
        print("⚠ Contact already exists.")
        return

    phone = validate_phone(input("Enter phone number: "))
    if not phone:
        return

    email = input("Enter email (optional, press Enter to skip): ").strip()
    address = input("Enter address (optional): ").strip()

    print("Available Groups:", ", ".join(AVAILABLE_GROUPS))
    group_input = input("Enter group: ")
    group = validate_group(group_input)
    if not group:
        return

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group,
        "last_updated": datetime.now().isoformat()
    }

    print(f"✅ Contact '{name}' added successfully!")
    save_contacts(contacts)


def view_all_contacts(contacts):
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)

    if not contacts:
        print("No contacts available.")
        return

    for name, data in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {data['phone']}")
        if data['email']:
            print(f"   📧 {data['email']}")
        if data['address']:
            print(f"   📍 {data['address']}")
        print(f"   👥 {data['group']}")
        print("-" * 40)


def search_contact(contacts):
    keyword = input("Enter name to search: ").lower()

    results = {
        name: data for name, data in contacts.items()
        if keyword in name.lower()
    }

    if results:
        print(f"\nFound {len(results)} contact(s):")
        print("-" * 50)
        for i, (name, data) in enumerate(results.items(), 1):
            print(f"{i}. {name}")
            print(f"   📞 Phone: {data['phone']}")
            if data['email']:
                print(f"   📧 Email: {data['email']}")
            if data['address']:
                print(f"   📍 Address: {data['address']}")
            print(f"   👥 Group: {data['group']}")
            print()
    else:
        print("No contacts found.")


def update_contact(contacts):
    name = validate_name(input("Enter contact name to update: "))
    if not name or name not in contacts:
        print("❌ Contact not found.")
        return

    print("Press Enter to keep existing value.")

    phone = input("New phone: ")
    email = input("New email: ")
    address = input("New address: ")

    print("Available Groups:", ", ".join(AVAILABLE_GROUPS))
    group = input("New group: ")

    if phone:
        validated_phone = validate_phone(phone)
        if not validated_phone:
            return
        contacts[name]["phone"] = validated_phone

    if email:
        contacts[name]["email"] = email.strip()

    if address:
        contacts[name]["address"] = address.strip()

    if group:
        validated_group = validate_group(group)
        if not validated_group:
            return
        contacts[name]["group"] = validated_group

    contacts[name]["last_updated"] = datetime.now().isoformat()

    print("✅ Contact updated successfully!")
    save_contacts(contacts)


def delete_contact(contacts):
    name = validate_name(input("Enter contact name to delete: "))
    if not name or name not in contacts:
        print("❌ Contact not found.")
        return

    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").lower()
    if confirm == "y":
        del contacts[name]
        print("🗑 Contact deleted successfully.")
        save_contacts(contacts)
    else:
        print("Operation cancelled.")


# =====================================
# Advanced Features
# =====================================

def export_to_csv(contacts):
    with open("contacts_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Address", "Group"])
        for name, data in contacts.items():
            writer.writerow([
                name,
                data["phone"],
                data["email"],
                data["address"],
                data["group"]
            ])
    print("📁 Contacts exported to contacts_export.csv")


def show_statistics(contacts):
    print("\n--- CONTACT STATISTICS ---")
    print(f"Total Contacts: {len(contacts)}\n")

    groups = {}
    recent_count = 0
    seven_days_ago = datetime.now() - timedelta(days=7)

    for data in contacts.values():
        group = data["group"]
        groups[group] = groups.get(group, 0) + 1

        updated_time = datetime.fromisoformat(data["last_updated"])
        if updated_time >= seven_days_ago:
            recent_count += 1

    print("Contacts by Group:")
    for group, count in groups.items():
        print(f"  {group}: {count} contact(s)")

    print(f"\nRecently Updated (last 7 days): {recent_count}")


# =====================================
# Menu System
# =====================================

def main():
    print("=" * 50)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)

    contacts = load_contacts()

    while True:
        print("\n" + "=" * 30)
        print("          MAIN MENU")
        print("=" * 30)
        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. View Statistics")
        print("8. Exit")
        print("=" * 30)

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            view_all_contacts(contacts)
        elif choice == "6":
            export_to_csv(contacts)
        elif choice == "7":
            show_statistics(contacts)
        elif choice == "8":
            save_contacts(contacts)
            print("\n" + "=" * 50)
            print("Thank you for using Contact Management System!")
            print("=" * 50)
            break
        else:
            print("❌ Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()
