from copy import copy,deepcopy

# shallow copy

adil_fvt_foods =["biriyani","mandi","tea","coffee"]

aaromal_fvt_foods = copy(adil_fvt_foods) #Shallow copy

aaromal_fvt_foods[0]= "friedrice"

print(aaromal_fvt_foods)

print(adil_fvt_foods)

# deepcopy

meghana_fvt_foods = [
    ["meals","sambar"],
    ["biriyani","lime"],
    ["burger","cold-coffee"]
]

nandana_fvt_foods = deepcopy(meghana_fvt_foods)

nandana_fvt_foods[0][0]="dosa"

print(meghana_fvt_foods)

print(nandana_fvt_foods)