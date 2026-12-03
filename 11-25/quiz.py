import numpy as np 

a = np.zeros((3,4))

print(f"a = \n{a}")

ms = [1,2,3,4]
bs = [2,4,6,8]

for i in range(4):
    this_m = ms[i]
    this_b = bs[i]

    vals = [this_m*j + this_b for j in range(3)]
    print(f"Before line 16, iteration {i}, a = \n{a}")
    a[:,i] = vals
    print(f"After line 16, iteration {i}, a = \n{a} \n \n \n")

print(f"a = \n{a}")