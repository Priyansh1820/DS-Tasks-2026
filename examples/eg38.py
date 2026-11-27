"""
For checking if url is correct or false
"""

url = "https://www.gmail.com"

if url.startswith("https://") or url.startswith("http://"):
    if url.endswith(".com") or url.endswith(".in") or url.endswith(".co"):
        print("Url is valid")
    else:
        print("url is invalid")
else:
    print("url is invalid")

