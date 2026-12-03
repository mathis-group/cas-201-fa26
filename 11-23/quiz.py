def censor(customer_data):
    all_keys = customer_data.keys()
    for key in all_keys:
        if key == "firstname":
            name = customer_data[key]
            customer_data[key] = "*"*len(name)
        elif key == "lastname":
            name = customer_data[key]
            customer_data[key] = "*"*len(name)
        elif key == "SSN":
            ssn = customer_data[key]
            customer_data[key] = "*"*len(str(ssn))
    return customer_data

customer_1 = {
    "firstname": "John",
    "lastname": "Smith",
    "DOB": "01/01/2000",
    "SSN": 123456789
}

censored_customer_1 = censor(customer_1)
print(f"censored_customer_1 = {censored_customer_1}")