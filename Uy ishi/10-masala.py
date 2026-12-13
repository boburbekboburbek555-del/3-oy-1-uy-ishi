user = {}

user["name"] = "Sardor"
user["age"] = 20
user["city"] = "Fergana"
user["email"] = "sardor@gmail.com"
user["job"] = "Developer"

print("Ism:", user["name"])

user["age"] = 21
user["city"] = "Tashkent"
user["phone"] = "+998901234567"
del user["email"]

print(user)
