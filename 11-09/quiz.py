from math import sqrt
xs = [1,2,3,4,5,6,7,8,9,10]
ys = [x**2 for x in xs]
zs = [0.0]*len(xs)

for i in range(len(xs)):
    z = sqrt(ys[i]) + xs[i]
    zs[i] = z

xyzs = dict()
for j in range(len(xs)):
    xyzs[j] = (xs[j], ys[j], zs[j])

print(f"xyzs = {xyzs}")
print(f"type(xs) = {type(xs)}")
print(f"type(xs[1]) = {type(xs[1])}")
print(f"type(xyzs) = {type(xyzs)}")
print(f"type(xyzs[1]) = type(xyzs[1])")
print(f"type(xyzs[1][1]) = {type(xyzs[1][2])}")