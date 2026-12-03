xs = [1,2,3,4,5,6,7,8,9,10]

ys = dict()

for i in range(len(xs)):
    ys[i] = str(xs[i])

xys = dict()

for j in range(len(xs)):
    xys[j] = (2*xs[i], 2*ys[i])

print(f"type(xys) = {type(xys)}")
print(f"type(xys[1]) = {type(xys[1])}")
print(f"type(xys[1][0]) = {type(xys[1][0])}")
