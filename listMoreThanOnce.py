numbers=[1,2,3,2,4,5,3,6,1]

seen=set()
duplicates=set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Numbers that appear more than once:", duplicates)