print("Welcome to the Bill Splitter App!")

while True:

    bill = float(input("\nEnter total bill amount: "))
    people = int(input("Enter number of people: "))
    tip = int(input("Enter tip percentage (0/5/10/15/20): "))

    if people <= 0:
        print("Error: Number of people must be greater than 0.")
    elif bill < 0 or tip < 0:
        print("Error: Bill amount and tip cannot be negative.")
    else:

        tip_amount = (tip / 100) * bill
        final_bill = bill + tip_amount
        per_person = final_bill / people

        print()

        print("Tip Amount: ",tip_amount)
        print("Final Bill (with Tip): ",final_bill)
        print("Each person should pay: ",per_person)

    choice = input("\nWould you like to calculate another bill? (y/n): ")

    if choice.lower() != "y":
        print("\nThank you for using the Bill Splitter App!")
        break