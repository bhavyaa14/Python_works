loan_amount = int( input("enter the loan amount:"))

tenure_year = int(input("enter loan tensure in year:"))

tenure_month = tenure_year*12

print("loan tenure in month:",tenure_month)

interest_rate = int(input("enter interest rate in %:"))

interest = interest_rate/(12*100)

print("interest rate:",interest)

EMI = (loan_amount * interest * (1 + interest) ** tenure_month) / ((1 + interest) ** tenure_month-1)

print("Emi:",EMI)

total_interest = (EMI * tenure_month) - loan_amount

print("total interest:",total_interest)

total_payable_amount = EMI * tenure_month

print("total payable amount:",total_payable_amount)