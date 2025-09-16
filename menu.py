def add_item(menu,item):
    menu.append(item)
    return menu
def remove_item(menu,item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found")
    return menu
def check_availability(menu,item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"
    
initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]

item1 = "Tacos"
removeitem = "Salad"
checkitem = "Pizza"

menu = add_item(initial_menu,item1)
menu = remove_item(menu, removeitem)

availability = check_availability(menu, checkitem)

print("Updated menu:", menu)
print("Availability:", availability)


