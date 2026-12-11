
    for key, value in kwargs.items():
        result = f"{key} : {value}"
    return result

print(show_order_info(customer="Ali", product="Laptop", quantity=2, city="Tehran"))