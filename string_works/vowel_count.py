# display vowel_count

     # set text

     # set vowels

     # set v_count

     # extract each character

     # chk character in vowel

     # increment v_count with one

text = "Apple Orange".casefold()

vowels = "aeiou"

v_count = 0

for ch in text:

   if ch in vowels:
      
      v_count += 1

print(f"vowel count={v_count}")
