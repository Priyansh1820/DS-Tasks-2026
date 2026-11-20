sale = 'Flipkart-Sale2024'
sale = sale.lower()
print(sale.replace('-',' '))

#2
product_name = ' OnePlus Nord-CE 3 '
product_name.strip()
product_name.upper()
print(product_name.replace('-',':'))

#3

product_code = 'ZOMATO-FOOD-2024'
def split_product_code(product_code):
    return product_code.split('-')

#4

name = 'Spotify_Premium_Offer'
print(name[8:15])

#5
product = 'Myntra Shirt'
price = 799.5
#Deal: Myntra Shirt is available at ₹799.50 only!
print(f"Deal: {product} is available at ${price} only!")