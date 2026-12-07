#finding type of a function using decorators. / count of times a functioins id called

def findtype(func):
    def wrapper():
        result = func()
        print("type :",type(result))
        return result
    return wrapper

@findtype
def greet():
    return "True"

@findtype
def greetboolean():
    return True

greet()
greetboolean()
