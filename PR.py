store={
    'Batman':{'price':120000,'quantity':8},
    'Spiderman':{'price':110000,'quantity':10},
    'Elsa':{'price':95000,'quantity':6},
    'Barbie':{'price':150000,'quantity':12},
    'Teddy':{'price':80000,'quantity':15},
    'Puzzle':{'price':60000,'quantity':7},
    'Car':{'price':90000,'quantity':7}}
cart={}
discount=0
total_price=0
special_pairs=[('Batman','Spiderman'),('Elsa','Barbie'),('Teddy','Puzzle')]
print('Available Toys in Store: ')
for item,info in store.items():
    print(f"{item} - Price: {info['price']} - Quantity: {info['quantity']}")
while(True):
    choice = input('Enter the toy to add to cart (or done to finish) ').title()
    if choice == 'Done':
        break 
    if choice in store:
        try:
            quantity = int(input('Enter quantity: '))
            if quantity <= 0:
                print("Quantity must be positive.")
                continue
        except ValueError:
            print("Invalid quantity. Please enter a number.")
            continue    
        if store[choice]['quantity'] >= quantity:
            store[choice]['quantity'] -= quantity
            if choice in cart:
                cart[choice] += quantity
            else:
                cart[choice] = quantity    
            print(f'{quantity} {choice} added to your cart! ')
        else:
            print('not enough quantity in stock.')
    else:
        print('choice not found in store.')
while(True):
    print("Your cart:", cart)
    print("1. Remove item")
    print("2. Reduce quantity")
    print("3. Exit edit menu")
    edit_choice = int(input("Choose an option: "))
    if edit_choice == 1:
        item = input("Enter item name to remove: ").title()
        if item in cart:
            store[item]['quantity'] += cart[item]
            del cart[item]
            print(f"{item} removed from cart.")
    elif edit_choice == 2:
        item = input("Item name: ").title()
        if item in cart:
            reduce_qty = int(input("Enter quantity to reduce: "))
            if reduce_qty >= cart[item]:
                store[item]['quantity'] += cart[item]
                del cart[item]
                print(f"{item} removed from cart.")      
            else:
                cart[item] -= reduce_qty
                store[item]['quantity'] += reduce_qty
                print(f"{reduce_qty} items removed from cart.")
        else:
            print("Invalid option")        
    elif edit_choice == 3:
        break
    else:
        print("Invalid option.")                
for pair in special_pairs:
    if pair[0] in cart and pair[1] in cart:
        discount+=0.1
for item, qty in cart.items():
    total_price += store[item]['price'] * qty
    final_price = total_price * (1 - discount)
print("Final cart:", cart )
print("Total price:", total_price) 
print("Discount:", discount * 100, "%")
print("Final price", final_price) 


