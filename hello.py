from random import choice

print("Version Control")
print("CP5639")

print("menu")
choice = input("Enter your choice: ")

while choice != "q":
    if choice == "1":
        print("Deposit Money")
    elif choice == "2":
        print("Transfer Money")
    elif choice == "3":
        print("Change Password")
    elif choice == "4":
        print("Withdraw Money")
    else:
        print("Invalid choice")

    print("menu")
    choice = input("Enter your choice: ")
print("bye bye!")