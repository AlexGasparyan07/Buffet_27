length=int(input("How long do you want your line? "))
way=input("Do you want a horizontal or vertical line? ")
print(" ")
if(way=="Horizontal"or way=="horizontal"):
    for x in range(0,length):
        print("*", end="")
elif(way=="vertical" or way=="Vertial"):
    for x in range(0,length):
        print("*")
else:
    print("That wasn't a direction. Goodbye.")

