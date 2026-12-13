words=["apple", "banana", "kiwi","cherry","mango"]

# 1st Method
# dict={}

# for word in words:
#     dict[word]=len(word)

# print(dict)   

# 2nd Method
dict ={word: len(word) for word in words}
print(dict)   