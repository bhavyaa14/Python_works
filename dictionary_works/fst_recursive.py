text = "ABCABB"

# Display first recursive character

# A

dict ={}

for t in text:

    if t in dict:

        print(t)

        break

    else:

        dict[t]=True