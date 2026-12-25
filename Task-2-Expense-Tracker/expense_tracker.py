
# =====================================
# DECODELABS - PROJECT 2
# EXPENSE TRACKER
# =====================================

print("=" * 40)
print("          EXPENSE TRACKER")
print("=" * 40)

print("Enter your expenses one by one.")
print("Type 'quit' to finish and see total.\n")

# Initialize total
total = 0
expense_count = 0

# Continuous expense input
while True:

    expense = input("Enter expense amount (Rs.): ")

    # Exit condition
    if expense.lower() == "quit":
        break

    # Convert input into number
    try:
        expense = float(expense)

        if expense < 0:
            print("Expense cannot be negative. Try again.\n")
            continue

        # Accumulator
        total = total + expense
        expense_count += 1

        print("Expense added successfully!")
        print("Current Total: Rs.", round(total, 2))
        print()

    except ValueError:
        print("Invalid input! Please enter a valid number.\n")


# Final summary
print("\n" + "=" * 40)
print("           EXPENSE SUMMARY")
print("=" * 40)

print("Total Expenses:", expense_count)
print("Total Spent: Rs.", format(total, ".2f"))

print("=" * 40)
print("Thank you for using Expense Tracker!")
print("=" * 40)
