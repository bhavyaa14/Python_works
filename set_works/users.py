sachin_friends = ["rahul","ganguly","raina","dhoni","jadeja"]

dhoni_friends = ["rahul","ganguly","raina","sachin","jadeja","kohli"]

# display all user

st1= set(sachin_friends)

st2 = set(dhoni_friends)

union =st1.union(st2)

print("all users:",union)

# display unique friends of sachin

difference = st1.difference(st2)

print("unique frnd of sachin:",difference)

# mutual frnds count

mutual_frnds = st1.intersection(st2)

print("mutual frnds count:",len(mutual_frnds))