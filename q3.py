
order_amount = float(input("Enter the order amount (₹): "))
membership_input = input("Do you have a membership? (yes/no): ")

is_member = membership_input.strip().lower() == "yes"

if order_amount < 0 or order_amount > 100000:
    print("Invalid order amount. Please enter an amount between ₹0 and ₹1,00,000.")
else:
    if order_amount >= 5000:
        discount_percent = 15
        eligibility_status = "Eligible for 15% discount"
    elif order_amount >= 2000 and is_member:
        discount_percent = 10
        eligibility_status = "Eligible for 10% member discount"
    else:
        discount_percent = 0
        eligibility_status = "Not eligible for a discount"

    discount_amount = (order_amount * discount_percent) / 100
    final_amount = order_amount - discount_amount

    print("Original Amount: ₹", order_amount)
    print("Discount Amount: ₹", discount_amount)
    print("Final Payable Amount: ₹", final_amount)
    print("Eligibility Status:", eligibility_status)