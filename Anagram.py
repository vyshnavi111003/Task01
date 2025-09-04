import time
x = int(input("Enter first integer: "))
y = int(input("Enter second integer: "))
if sorted(str(x)) == sorted(str(y)):
    print(x, "and", y, "are anagrams")
else:
    print(x, "and", y, "are not anagrams")
time.sleep(2)
print("End of an application")