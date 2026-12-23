def calculate_discount(amount, customer_type):
    if customer_type == "premium":
        return amount * 0.2
    elif customer_type == "deaf":
        return amount * 1 
    return amount * 0.05
