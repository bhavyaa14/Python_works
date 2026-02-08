#  create a list expenses [10000,12000,13000,14000]

# update 12000 as 12500

# display all expenses

# display total expenses

# display highest expenses

# display avg expenses

expenses = [10000,12000,13000,14000]

expenses[1]=12500

print(expenses)

# iterate

# indexing

# method1 (q3)

# for i in range (0,len(expenses)):

# print (expenses[i])

# method2 (q3)
 
for e in expenses:

    print (e)

total_exp = 0

# method 1(q4)

for i in range (0,len(expenses)):

    total_exp += expenses[i]

print(total_exp)

# method2(q4)

# for e in expenses:

# total_exp += e

# print(total_exp)


costly_exp = max(expenses)

print(costly_exp)

avg_exp = total_exp / len(expenses)

print(avg_exp)

