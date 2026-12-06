str = input("Enter a string: ")

# rev = str[::-1]

# if str == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# Using another method

flag = True

for i in range(len(str)//2):
    if str[i] != str[len(str)-1-i]:
        flag = False
        break

    
if flag:
        print('Palindrome')
else:
        print('Not Palindrome')