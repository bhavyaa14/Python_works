file_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\greetings.txt"

fw = open(file_path,"w")

greeting_list = ["Good morning","good afternoon","good evening"] 

for g in greeting_list:

    fw.write(g +"\n")