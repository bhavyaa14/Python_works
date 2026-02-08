file_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\word1.txt"

fr = open(file_path,"r")

words= fr.read().split(" ")

wc = {}

for w in words:

    w = w.strip().lower()

    if w in wc:

        wc[w]+=1

    else:

        wc[w]=1

print(wc)