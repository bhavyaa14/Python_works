bill_amount = int(input("enter bill amount:"))

dines = int(input("enter no of dines:"))

tip_amount = (12/100)*bill_amount

gst_amount = (8/100)*bill_amount

total_amount = gst_amount + bill_amount + tip_amount

print("Total amount:",total_amount)

individual_split = total_amount/dines

print("Individual split:",individual_split)