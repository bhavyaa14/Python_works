file_path ="C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\job_posting.csv"

fr = open(file_path,"r")

job_posting = []

for line in fr:

    data = line.rstrip("\n").split(",")

    dictionary = {"job_id":data[0],"company_name":data[1],"job_title":data[2],"location":data[3],"job_type":data[4],"salary":data[5],"posted_date":data[6]}

    job_posting.append(dictionary)

print(job_posting)


