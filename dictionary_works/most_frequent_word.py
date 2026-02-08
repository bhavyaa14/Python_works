# display most frequent word

text ="this is a python program to find most recursive word this python program is simple"

word_count ={}

words = text.split(" ")

for w in words:

  if w in word_count:

    word_count[w]+=1

  else:

    word_count[w]=1
    
print(word_count)

# method1: sorting dict with respect to value

srt_wc = sorted(word_count,reverse=True,key=word_count.get)

print(srt_wc)

# method2

max_val = max(word_count.values())

for k,v in word_count.items():
  
  if v == max_val:

    print(k,v)