# Problem 1: Customer Discount Eligibility

# Get user input
purchase_amount = float(input("Enter purchase amount: "))
membership_status = input("Are you a member? (yes/no): ").lower()

# Determine discount
if membership_status == "yes":
    if purchase_amount >= 100:
        discount = 0.15
    else:
        discount = 0.05
else:
    if purchase_amount >= 150:
        discount = 0.10
    else:
        discount = 0.0

# Calculate final price
final_price = purchase_amount * (1 - discount)

# Output
print(f"Discount applied: {int(discount * 100)}%")
print(f"Final price: ${final_price:.2f}")
