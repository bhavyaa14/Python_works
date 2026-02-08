arr = [10,11,12,13,11,10,14]

for i in range(len(arr)):

   for j in range(i+1,len(arr)):

    if arr[i]==arr[j]:

        print(arr[i])

        break
