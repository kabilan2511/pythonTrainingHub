# create a decorator named execution time, that calculates and print how much time afunctions takes to print. function should print 1 to 1 lakh.
import time

def calctime(func1):

    def wrapper(num1,num2):

        start = time.time()

        result = func1(num1,num2)

        end = time.time()

        print("Execution time of funtion:", end - start, "seconds")

        return result

    return wrapper

@calctime
def onetolakh(num1,num2):
    for i in range(num1,num2):
        print("Nums",i)
        # continue
    return "Function completed"

print(onetolakh(1,100001))





