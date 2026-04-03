
#Question 1:
def add_item(inventory, name, quantity):
    inventory[name] = inventory.get(name, 0) + quantity

#Question 2:
def remove_item(inventory, name, quantity):
    if name in inventory and inventory[name] >= quantity:
        inventory[name] -= quantity
    else:
        print(f"Error: Insufficient stock for {name}")

#Question 3:
def merge_inventories(inventory, new_inventory):
    for name, quantity in new_inventory.items():
        inventory[name] = inventory.get(name, 0) + quantity

#Question 4:
def delete_product(inventory, name):
    inventory.pop(name, None)
    
my_stock = {"Laptop": 5, "Mouse": 10}
add_item(my_stock, "Keyboard", 3)
remove_item(my_stock, "Laptop", 2)
print(my_stock)