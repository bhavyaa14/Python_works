fruits = {"a":"apple","b":"banana","c":"cherry","d":"dragon-fruit"}

# def get(key)

print(fruits.get("b"))

# def pop(key)

popped_value = fruits.pop("d")

print(fruits)

# def keys()

for k in fruits.keys():

    print(k)

# def values()

for v in fruits.values():

    print(v)

# def items()

for k,v in fruits.items():

    print(k,v)

# def update()

fruits.update(o="orange")

print(fruits)