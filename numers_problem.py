# count of odd and even numbers in a digit

number = 12345670


odd_count = 0
even_count = 0

while number > 0:
    digit = number % 10
    
    if digit % 2 == 0:
      even_count += 1
    else:
      odd_count += 1

    number //= 10

print(f"even count : {even_count} odd count : {odd_count}")

#smallest and largest digit in a number

smallest_digit = number % 10
lar_digit = number % 10

while number > 0:
    digit = number % 10

    if digit > lar_digit:
        lar_digit = digit
    if digit < smallest_digit:
        smallest_digit = digit

    number //= 10

print(f"lar num in digit : {lar_digit}, smallest num in digit : {smallest_digit}")


# multiplication of numbers in a digit

number1 = 23

mul_res = 1

while number1 > 0:
    digit = number1 % 10

    mul_res = mul_res * digit

    number1 = number1 // 10

print(f"multiplication of a digit: {mul_res}")

  



