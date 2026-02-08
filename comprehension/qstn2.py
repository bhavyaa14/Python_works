# create new list of words starting with vowels

words = ["apple","banana","carrot","drumstick","egg","fish"]

vowel_words = [ w for w in words if w[0].lower()in "aeiou"]

print(vowel_words)

# print longest word from words

longest_word = max(words,key=len)

print(longest_word)

shortest_word = min(words,key=len)

print(shortest_word)

word_dict = {w:len(w) for w in words}

print(word_dict)
