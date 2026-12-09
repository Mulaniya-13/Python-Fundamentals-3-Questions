tuple=(1, 2, 3, 4, 5)

tup1=()
tup2=()
for i in tuple:
    if i % 2 == 0:
        tup1 += (i,)
    else:
        tup2 +=(i,)


print(f"tuple of all even numbers: {tup1}")
print(f"tuple of all odd numbers: {tup2}")