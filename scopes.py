count = 0

def increase():
    global count
    count = count + 1
    print(count)

increase()
increase()

print(count)



############

def outer():
    message = "This is an example to outer"

    def inner():
        print(message)
    inner()

outer()


## nonlocal

def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    inner()

    print(count)

outer()


#closures


def outer():
    message = "Hello"

    def inner():
        print(message)

    return inner

my_function = outer()
my_function()