# Restaurant Bill Splitting among friends program.

# Defining variables
tip = 0.21
no_people = 4
bill_amount = 4000

def calculate_split(no_people, bill_amount, tip):
    # Total payment amount including the tip to be split among friends.
    total_amount = bill_amount * (1 + tip)
    # Payable amount by each individual splitting the total amount.
    payable_amount = total_amount / no_people
    # Showing total amount payable.
    print(f"Total amount payable to be shared among your friends is: {total_amount}")
    # The total payable amount to be shown to each customer.
    print(f"Your payable amount is: {payable_amount}")

calculate_split(no_people, bill_amount, tip)
