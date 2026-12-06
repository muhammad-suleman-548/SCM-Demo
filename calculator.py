
def calculate_discount(price, customer_type):
    if customer_type == "member":
<<<<<<< HEAD
        return return price * 0.25
=======
        return price * 0.30
>>>>>>> discount-30

    return price * 0.10


price = 1000
discount = calculate_discount(price, "member")

print("Original Price:", price)
print("Discount:", discount)
print("Final Price:", price - discount)

print("SCM Project Updated")
print("Member discount feature completed")