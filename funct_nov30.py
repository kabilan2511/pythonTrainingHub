
#factorial of a number

# def factnum(num1):

#     factorial = 1

#     while(num1 > 0):

#         factorial = factorial * num1
#         num1 -= 1
#         print(num1)
#     return factorial


# print(factnum(5));


# number is print or not

def primenum(num1):
    if(num1 <= 1):
        print("Not a prime number")

    for i in range(2,num1):
        if(num1 % i == 0):
            print("Not a prime number")
            return
        else:
            print("Its a prime number")
            return

primenum(97)
        
