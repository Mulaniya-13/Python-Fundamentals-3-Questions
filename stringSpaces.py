string = input("Enter a string: ")

count=0

for i in string:
    if i==" ":
        count+=1

print("Number of spaces in the string:", count)