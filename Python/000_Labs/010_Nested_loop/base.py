sign=input("What symbol would you like to use? ")
length=int(input("How long do you want the box to be? "))
height=int(input("How tall do you want the box to be? "))
for y in range(0,height):
        for x in range(0,height):
                print(sign, end="")
        for a in range(0,1):
                print("")
