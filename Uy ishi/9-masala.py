car = {
    "brand": "BMW",
    "model": "X5",
    "year": 2020,
    "color": "White",
    "price": 50000,
}

print("Model:", car["model"])

car["year"] = 2024
car["color"] = "Black"
car["price"] = 65000
del car["year"]

print(car)
