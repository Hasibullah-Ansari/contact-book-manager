
"""Contact Book Manager (short version) - Python Lab Mini Project"""

import json

FILE = "contacts.json"


def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)


def ask_phone():
    while True:
        phone = input("Phone (10 digits): ").strip()
        if not phone.isdigit():
            print("No letters or symbols allowed. Use digits only.")
            continue
        if len(phone) != 10:
            print("Invalid phone number. Enter exactly 10 digits.")
            continue

        exists = False
        for info in load().values():
            if info["phone"] == phone:
                exists = True
                break
        if exists:
            print("Phone number already exists :(")
            continue
        else:
            print("contact succesfully added!! :)")
        return phone


def ask_email():
    while True:
        email = input("Email: ").strip()
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("Invalid email. Example: name@example.com")


def add(contacts):
    name = input("Name: ").strip().title()
    if not name or name in contacts:
        print("Name is empty or already exists.")
        return
    contacts[name] = {"phone": ask_phone(), "email": ask_email()}
    save(contacts)
    print("Contact added!")


def search(contacts):
    term = input("Search name: ").strip().lower()
    found = [n for n in contacts if term in n.lower()]
    for n in found:
        print(n, "|", contacts[n]["phone"], "|", contacts[n]["email"])
    if not found:
        print("No match found.")


def update(contacts):
    name = input("Name to update: ").strip().title()
    if name in contacts:
        contacts[name] = {"phone": ask_phone(), "email": ask_email()}
        save(contacts)
        print("Contact updated!")
    
    else:
        print("Contact not found.")


def delete(contacts):
    name = input("Name to delete: ").strip().title()
    if name in contacts:
        del contacts[name]
        save(contacts)
        print("Contact deleted!")
    else:
        print("Contact not found.")


def view_all(contacts):
    if not contacts:
        print("No contacts yet.")
    for name in sorted(contacts):
        print(f"{name:<15}{contacts[name]['phone']:<13}{contacts[name]['email']}")


def main():
    contacts = load()
    actions = {"1": add, "2": search, "3": update, "4": delete, "5": view_all}
    while True:
        print("\n--- CONTACT BOOK ---")
        print("1.Add  2.Search  3.Update  4.Delete  5.View All  6.Exit")
        choice = input("Choose: ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice](contacts)
        else:
            print("Invalid choice.")


main()