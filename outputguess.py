a = [1, 2, 3]
b = a   #point to same 

a = a + [4]  #new list for a while b points to og
b.append(5)  #new list for b nothing points to og , eligible for gc

print(a)
print(b)
print(a is b)  #false

a = [[1, 2], [3, 4]]
b = a.copy()  #point to same outer list

a[0] = [5, 6] #same outer list inner ref of 0 change
b[1].append(7)  #same outer list inner ref for 1 change

print(a) # [[5,6],[3,4]]
print(b) #[[1,2],[3,4,7]]
print(a[0] is b[0])  #false new a0 b0 is og
print(a[1] is b[1])  #false a1 is og b1 is new