
def evenrodd(num):
    if num % 2 == 0:
        print("Its a even number")
    else:
        print("Its a odd number")

def primenum(num):
    if num <= 1:
        print("Not a prime number")
        return
    for i in range(2,num):
        if num % i == 0:
            print("its not a prime number")
            return
    else:
        print("Its a prime number")