def change(a, b):
    a.append(4)
    b = [10, 20]

x = [1, 2, 3]
y = [5, 6]

change(x, y)

print(x) #1,2,3,4
print(y) #5,6