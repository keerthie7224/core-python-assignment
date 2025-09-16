def calculate(cart_items):
    if not cart_items:
        return "cart is empty"
    total=sum(cart_items.values())
    if(len(cart_items)>5):
        total=total*0.9
    return total
cart_items={'Laptop':50000,'HeadPhones':2000,'Mouse':1000,'Keyboard':1000,'Wires':200,'cpu':25000}
result=calculate(cart_items)
if isinstance(result,str):
    print(result)
else:
    print('Total Price:',int(result))
