import numpy as np

def scale(values):
    return values * 2

temps_list = [10, 20, 30]
temps_array = np.array([10, 20, 30])

print(f"scale(temps_list) = {scale(temps_list)}")
print(f"scale(temps_array) = {scale(temps_array)}")

above = temps_array > 15
print(f"above = {above}")
print(f"above.sum() = {above.sum()}")