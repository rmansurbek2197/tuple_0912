#1
result = tuple(i**2 for i in range(1, 21) if i % 2 == 0)
print(result)

#2
result1 = tuple(i for i in range(1, 51) if i % 3 == 0)
print(result1)

#3
my_list = ["hello", "worldd", "somsa", "bobur"]
result = tuple(len(s) for s in my_list)
print(result)

#4
result = tuple(
    son for son in range(1, 101)
    if ((son % 10) + (son // 10)) % 2 == 0
)

print(result)

#5
words = ["python", "tuple", "set", "loop"]

first_letters = tuple(word[0] for word in words)

print(first_letters)

#6
tubs = []
for son in range(2, 31):
    if all(son % b != 0 for b in range(2, son)):
        tubs.append(son)

print(tuple(tubs))
