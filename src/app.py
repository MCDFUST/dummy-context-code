def calculate_discount(amount, customer_type):
    if customer_type == "premium":
        return amount * 0.2
    return amount * 0.05
