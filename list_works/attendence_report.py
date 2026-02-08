#  H - Holiday
#  P - Present
#  L - Leave

attendance = ["H","P","P","P","P","L","H","H","P","P","P","P","L","H"]

# cmpny_total_no of working days

# total_no of leaves

#  how many leave taken consecutively


working_days = 0

for a in attendance:

    if a != "H":

        working_days += 1

print(working_days)


total_no_of_leaves =0

for a in attendance:

    if a == "L":

        total_no_of_leaves += 1

print(total_no_of_leaves)