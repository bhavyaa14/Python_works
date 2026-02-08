text = "goodmorning"

char_count ={}

# for t in text:

#     if t in char_count:

#         char_count[t]+=1

#     else:

#         char_count[t]=1

# print(char_count)



for ch in set(text):

    char_count[ch]=text.count(ch)

print(char_count)

# max_freq_value

max_frequency = 0

max_frequency_dictionary = {}

for k,v in char_count.items():

    if v > max_frequency:

     max_frequency = v

     max_frequency_dictionary.clear()

     max_frequency_dictionary[k] = v

print(max_frequency_dictionary)

