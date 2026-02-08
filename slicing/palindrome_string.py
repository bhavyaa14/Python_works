arr = ["word","madam","racecar","car"]

# for i in arr:

#     if i == i[::-1]:

#         print(i)


palindrome_words = [w for w  in arr if w == w[::-1]]

print(palindrome_words)

reversed_array = arr[::-1]

print(reversed_array)