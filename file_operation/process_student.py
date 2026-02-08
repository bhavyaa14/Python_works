all_student_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\all_student.txt"

passed_student_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\passed_student.txt"

failed_student_path = "C:\\Users\\bhavy\\OneDrive\\Desktop\\Development journey\\python_works\\file_operation\\failed_student.txt"

all_student_ref = open(all_student_path,"r")

failed_student_ref = open(failed_student_path,"r")

passed_student_ref = open(passed_student_path,"w")

all_student_set = set()

failed_student_set = set()

for name in all_student_ref:

    all_student_set.add(name.rstrip("\n"))

print(all_student_set)

for name in failed_student_ref:

    failed_student_set.add(name.rstrip("\n"))

print(failed_student_set)

passed_student_set = all_student_set.difference(failed_student_set)

print(passed_student_set)

for name in passed_student_set:

    passed_student_ref.write(name + "\n")