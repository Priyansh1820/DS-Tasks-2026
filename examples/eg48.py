# Access values from the dictionary

book = {
    "title" : "become a python developer",
    "description": "Top 10 tricks and tips for python developer",
    "publication year": 2026,
    "price": 150.50
}

print(book)

#access key wise values

print(book["publication year"])

print(book.get("price"))

#Update the information in the dictionary

book["publication year"] = 2027

print(book)
