

def addtwonum(n1,n2):
    return n1+n2

print(addtwonum(1,7))


def evenrodd(n1):
    if(n1 % 2 == 0):
        print("Its a even number")

    else:
        print("Its odd number")
    
evenrodd(int(input("enter a num ")))


def largestthree(num1,num2,num3):
    largest = num1

    if(num2 > largest):
        largest = num2

    if(num3 > largest):
        largest = num3

    return largest

print(largestthree(1,4,6))



