# Problem 2: Employee Performance Bonus

# Get user input
salary = float(input("Enter annual salary: "))
score = float(input("Enter performance score (0-100): "))

# Determine bonus percentage
if 90 <= score <= 100:
    bonus_rate = 0.20
elif 80 <= score <= 89:
    bonus_rate = 0.10
elif 70 <= score <= 79:
    bonus_rate = 0.05
else:
    bonus_rate = 0.0

# Calculate bonus amount
bonus_amount = salary * bonus_rate

# Output
print(f"Performance Bonus: {int(bonus_rate * 100)}%")
print(f"Bonus Amount: ${bonus_amount:,.2f}")
