# decorator that prints message before excecuting function.

def decorator_func(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args,**kwargs)
        print("Function completed")
        return result
    return wrapper

@decorator_func
def sub(a,b):
    return a-b

print(sub(10,5))


# decorator accepts a function with two args before excecuting original function.

# def decorator_sum(fun):
#     def wrapper(num1,num2):
#         print("sum is",num1+num2)
#         return fun(num1,num2)
#     return wrapper

# @decorator_sum
# def diff(num1,num2):
#     print("diff is")
#     return num1-num2

# print(diff(10,5))

