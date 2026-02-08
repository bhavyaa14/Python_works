file_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\words.txt"

fr = open(file_path, "r")

vowels = "aeiou"

for v in fr:
    
    word = v.strip().lower()
    
    if word[:1] in vowels:

        print(word)       
       