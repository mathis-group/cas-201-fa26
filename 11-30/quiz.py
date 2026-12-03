def add_reading(readings, value):
    readings.append(value)

def scaled(readings, factor):
    new_readings = []
    for r in readings:
        new_readings.append(r * factor)
    return new_readings

temps = [20.0, 22.5]

add_reading(temps, 25.0)

doubled = scaled(temps, 2)
result = add_reading(temps, 30.0)

print(f"temps = {temps}")
print(f"doubled = {doubled}")
print(f"result = {result}")