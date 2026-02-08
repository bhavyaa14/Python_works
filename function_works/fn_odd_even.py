# create a function odd_even with one parameter(num)
#  function return odd if num is odd else return even

def odd_even (num):

    return f"even" if num % 2 == 0 else "odd"

print(odd_even(12))


# odd_even


def odd_even (num):

    if num % 2 == 0:

        return "even"
    
    else:

        return "odd"
    
result = odd_even(12)

print(result)