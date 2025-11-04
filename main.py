# zip() = Combines multiple iterables (lists, tuples, sets, dictionaries)
#         into a single iterator().
#         Makes managing multiple indices easier

names = ["Spongebob", "Patrick", "Squidward"]
ages = [30, 35, 50]
jobs = ["Cook", "Unemployed", "Cashier"]

# Managing multiple different indices can be difficult as shown
'''
for i in range(len(names)):
    name = names[i]
    age = ages[i]
    print(f"{name} is {age} years old")
'''

# Let's use the zip() function to zip iterables together
data = zip(names, ages, jobs)

for name, age, job in data:
    print(f"{name} is {age} years old {job}")
