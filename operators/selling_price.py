purchase_price = int (input("enter purchase price"))

profit_margin = int(input("enter profit in %"))

GST = 8

profit = (profit_margin/100)*purchase_price

selling_price = purchase_price + profit

gst_amount = (GST/100)*selling_price

total_amount = selling_price + gst_amount

print(total_amount)
