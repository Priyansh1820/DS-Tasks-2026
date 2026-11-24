stock = {'kiwi': {'qty': 10, 'price': 120},
         'apple': {'qty': 12, 'price': 234}, 
        'mango': {'qty': 22, 'price': 214}} # main stock 

menu = """
                    MENU 
            press 1 for Product Manager 
            press 2 for customer 
            press 3 for exit
        """
status = True
while status:        
    print(menu)
    
    choice = int(input("Enter your role : "))
    if choice == 1:
        print("Welcome to product management department ") 
        product_manager_menu = """
                            MENU 
                        1) Add product 
                        2) View Product 
                        3) Delete Product
                        4) Exit 
                    """
        manager_flag = True 

        while manager_flag:
            sub_dict = {} # in detailed dictionary 
            
            print(product_manager_menu)
            manager_choice = int(input("Enter your choice : "))
            if manager_choice == 1:
                product_name = input("Enter product name : ")
                qty = int(input("Enter no. box qty : "))
                price = int(input("Enter price : "))
                
                if product_name in stock.keys():
                    sub_dict["qty"] = stock[product_name]["qty"] + qty
                    sub_dict["price"] = price
                else:
                    sub_dict["qty"] = qty 
                    sub_dict["price"] = price
                    
                stock[product_name] = sub_dict
                print(stock)
            
            elif manager_choice == 2:
                print("View product: ")
                print("Product Name  \t\t QTY.  \t\t Price ")
                for k in stock.keys():
                    print(f"{k} no of boxes Qty. {stock[k]['qty']} Per box price Rs. {stock[k]['price']}")

            elif manager_choice == 3:
                product_name = input("Enter which product you want to remove: ")
                if product_name in stock.keys():
                    stock.pop(product_name)

            elif manager_choice == 4:
                manager_flag = False
            
    elif choice ==2:
        cart={}
        
        for pr in stock:
            print(f"{pr}: {stock[pr]['price']}")
        pr_selected = input("Please enter the product you want to purchase: ").strip().lower()
        
        if pr_selected not in stock:
            print("Product not found in stock!")

        else:
            qty_selected = int(input("Please enter the quantity you want to purchase: "))
        
            if qty_selected > stock[pr_selected]["qty"]:
                print("Quantity selected is more than the available quantity")
            else:
                # 1. Deduct quantity from stock
                stock[pr_selected]["qty"] -= qty_selected

                # 2. Add product to cart (or update quantity if already in cart)
                price_per_item = stock[pr_selected]["price"]
                if pr_selected in cart:
                    cart[pr_selected]["qty"] += qty_selected
                else:
                    cart[pr_selected] = {
                        "qty": qty_selected,
                        "price": price_per_item*qty_selected
                    }

                print(f"Added {qty_selected} {pr_selected}(s) to cart!")
                print("Current Cart:", cart)
                print(f"Remaining {pr_selected} stock: {stock[pr_selected]['qty']}")
            



    elif choice ==3 :
        status = False
        
    else:
        print("invalid input")

"""

"""