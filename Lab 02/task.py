contacts = {}

while True:
    # Take contact information
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    phone = input("Enter phone number: ")

    # Store first and last name as a tuple key
    contacts[(first_name, last_name)] = phone

    # Ask if the user wants to add another contact
    choice = input("Do you want to add another contact? (yes/no): ")

    if choice.lower() != "yes" and choice.lower() != "y":
        break

# Ask the user which contact they want to search
search_first = input("\nEnter first name to search: ")
search_last = input("Enter last name to search: ")

search_key = (search_first, search_last)

# Search for the contact
if search_key in contacts:
    print("Phone number:", contacts[search_key])
else:
    print("Contact not found.")