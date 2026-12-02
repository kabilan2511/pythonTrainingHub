

# accept a strin in a function and check if its palindrome or not


# def checkpalindrom(value):
#     if isinstance(value, str):

#         reverse = ""

#         for ch in value:
#             reverse = ch + reverse

#         if value == reverse:
#             print("Palindrome")
#         else:
#             print("Not a palindrome")
#     else:
#         print("Input is not a string")

# checkpalindrom("madam")


def my_decorator(func):
    def wrapper():
        print("Function is about to run")

        result = func()

        print("Function returned:", result)

        return result
    return wrapper


@my_decorator
def greet():
    return "Hello"

greet()

