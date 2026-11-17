import random

amount=int(input("How many numbers would you like to create? "))
thislist=(1,2,3,4,5,6,7,8,9,10)
for x in range(1,amount):
    print(random.choice(thislist),end=", ")
print(random.choice(thislist))
    