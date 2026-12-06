
def calculate_discount(price, customer_type):
    if customer_type == "premium":
        return price * 0.30

    if customer_type == "member":
        return price * 0.20

    return price * 0.10


price = 1000
discount = calculate_discount(price, "premium")

print("Original Price:", price)
print("Discount:", discount)
print("Final Price:", price - discount)
