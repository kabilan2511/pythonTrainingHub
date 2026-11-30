# for loop in list

numbers = [1, 2, 3, 4, 5]
res = []

for num in numbers:
    res.append(num ** 2)

print(res)


#### List Comprehension

word = "python"

res = [char.upper() for char in word]

print("".join(res))

#remove spaces

sentence = "Python is easy"

result = [char for char in sentence if char !=" "]

print("".join(result))


## while loop

count = 0

# while count <= 5:
#     print(count)
#     count += 1


## while with input

# number = int(input("Enter a number: "))
# if number > 0:
#    print(f"number {number} is positive")
  
dig = 9876
total = 0

while dig > 0:
    total += dig % 10
    dig //= 10

print(total)




