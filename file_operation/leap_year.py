file_path ="C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\year.txt"

fr = open(file_path,"r")

for y in fr:

    year = int(y.strip())

    if year % 100 ==0 and year % 400 ==0 or year % 100 !=0 and year % 4 ==0:

        print(year)




   






      




