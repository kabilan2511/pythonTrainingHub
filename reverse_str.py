# reverse a string

str = "HI welcome to python"

print(str[::-1]);

#using reversed

rev = " ".join(reversed(str));

print("using reversed:",rev);


#using for loop

for ch in range(len(str)-1,-1,-1):
    print(str[ch])

