friends_list=[('a',1),('b',2)] #each iteration returns a tuple and it is destructured into key and value
for key,value in friends_list:
    print(key,value)

friends_dict={'a':1,'b':2}    #each iteration returns only key which is not enough to destructure,,, so we use .item() to get the pair
for key,value in friends_dict.items():
    print(key,value)