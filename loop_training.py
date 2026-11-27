# loop training in python

# 1. reverse a string using for loop

# str = "Hi welcome to python"

# for ch in range(len(str)-1, -1, -1):
#       print(str[ch], end="");

# 2. print 1 to 10 using for loop

for i in range(1,11):
    print(i);

# 3. 10 to 1 using for loop

for i in range(10,0,-1):
    print(i);

# 4. print even numbers from 1 to 20 using for loop

for i in range(1,21):
    if i%2==0:
        print(i);

# 5. Count how many vowels are present in a string.

str = "Hi welcome to python"

for ch in str:
    if ch.lower() in "aeiou":
        print(ch);

# 6. display count of 
