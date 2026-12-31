def my_decorator(passed_actual_func):
        print("Inside my decorator")
        #call the function
        passed_actual_func()
        print("After function")

        return passed_actual_func

@my_decorator   ### actual_func = my_decorator(actual_func)
def actual_func():
    print("Hello")

actual_func()

