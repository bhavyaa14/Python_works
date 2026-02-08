words = ["hello","hai","madam","racecar","pangram"]

file_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\word.txt"

fw = open(file_path,"w")

for w in words:

    if w == w[::-1]:

        fw.write(w+"\n")


