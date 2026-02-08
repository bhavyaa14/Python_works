# word_count

text ="hello hai hello hai hai"

# step1: split text to words

words= text.split(" ")

# step2: create an empty dictionary

wc = {}

# step3: 

for w in words:

    if w in wc:

        wc[w]+=1

    else:

        wc[w]=1

print(wc)