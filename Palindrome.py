import time
String = input("Enter a string: ")
if String == String[::-1]:
    print(String, "is a palindrome")
else:
    print(String, "is not a palindrome")
time.sleep(2)
print("End of an application")

