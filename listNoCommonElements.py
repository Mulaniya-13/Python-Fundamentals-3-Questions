# Share no common elements
list1=[1,2,3,4]
list2=[5,6,7,8]

# Share common elements
list3=[1,2,3]
list4=[3,4]


#1st Method
# if set(list1).isdisjoint(set(list2)):
#     print("No common elements")
# else:
#     print("Common elements found")

# if set(list3).isdisjoint(set(list4)):
#     print("No common elements")
# else:
#     print("Common elements found")    

#2nd Method
if len(set(list1).intersection(set(list2)))==0:
    print("No common elements")
else:
    print("Common elements found")

if len(set(list3).intersection(set(list4)))==0:
    print("No common elements")
else:
    print("Common elements found")