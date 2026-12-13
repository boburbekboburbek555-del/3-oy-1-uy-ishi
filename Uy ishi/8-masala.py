book = {
    "title": "Alkimyogar",
    "author": "Paulo Coelho",
    "price": 50000,
    "pages": 200,
}

print("Kitob:", book["title"])
print("Muallif:", book["author"])

book["price"] = 60000
book["pages"] = 250
del book["author"]

print(book)
