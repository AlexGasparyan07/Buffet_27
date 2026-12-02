import requests
choice=input("What pokemon would you like to learn about? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/"+choice).json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
print(pokemon["name"])
print("Your pokemon's height is " +str(pokemon["height"])+".")
print("Your pokemon's weight is "+str(pokemon["weight"])+".")
print("Your pokemon's type is " +pokemon["types"][0]["type"]["name"]+".")
print("Your pokemon's ability is " +pokemon["abilities"][0]["ability"]["name"]+".")
print("Your pokemon's ID number in the game index is "+str(pokemon["id"])+".")