arr = [1,2,4,5]

#      0 1 2 3   

#      i j

for i in range(0,len(arr)-1):
        
        j = i+1

        difference = arr[j] - arr[i]

        if difference != 1:
                
                print(arr[i]+1,"is missing")

                break
                