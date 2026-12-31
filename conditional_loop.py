# Print out numbers from 1 to 100 (including 100).
for number in range (1,101):
    if number%3 ==0 and number%5==0 :
        print("FizzBuzz")
    elif number%5==0:
        print("Buzz")
    elif number%3 ==0 :
        print("Fizz")
    else:
        print(number)
# But, instead of printing multiples of 3, print "Fizz"
# Instead of printing multiples of 5, print "Buzz"
# Instead of printing multiples of both 3 and 5, print "FizzBuzz".


##KEEP THE ORDER OF CONDITIONS IN MIND