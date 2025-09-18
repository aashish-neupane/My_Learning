mydct = {
"name" : ("aashish", "neupane"),
"phonne number" : 1234567891,
"address" : "USA",
"weight in Pound" : 180.5,
 


}

print(mydct)
print(mydct["name"]) #returns errors if wrong key is given
print(mydct["address"])

print("change of address")
mydct["address"] = "Nepal"
print(mydct)
print(mydct["address"])

print(mydct.keys())
print(mydct.values())
print(mydct.items())
print(mydct.get("name")) #does not returns errors if wrong key is given. it prints "none"
print(mydct.get("nickname"))
