file_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\greetings.txt"

fa = open(file_path,"a")

food_items = ["idly","tea","dosa"]

for item in food_items:

    fa.write(item + "\n")