cart_total = int(input("How much is your total?"))
shipping_speed = input("What shipping speed do you want to choose? Express, Overnight, or Standard? ")


def calculate_checkout(cart_total, shipping_speed):
    if shipping_speed == "Express":
        shipping_fee = 20
    elif shipping_speed == "Overnight":
        shipping_fee = 35
    elif shipping_speed == "Standard" and cart_total >= 100:
        shipping_fee = 0
    elif shipping_speed == "Standard" and cart_total <= 100:
        shipping_fee = 10
    else:
        print("Error! Shipping fee is now 0.")
    final_bill = cart_total + shipping_fee
    return final_bill

print(calculate_checkout(cart_total, shipping_speed))
