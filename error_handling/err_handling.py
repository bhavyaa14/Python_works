num1 = int(input("Enter num1:"))

num2 = int (input("Enter num2:"))

try:

    div_res = num1 / num2

    print(div_res)

except Exception as e:

    num2 = int (input("Enter number2:"))

    div_res = num1 / num2

    print(div_res)

finally:

  print("send text msg to user ph no")

  print("send email confirmation")




