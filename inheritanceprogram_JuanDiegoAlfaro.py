class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

# same method name for every product type (polymorphism)
    def price_for(self, quantity):
        return self.price * quantity

    def discount(self, quantity):
        return 0

# applies a bulk discount when the customer buys 5 or more
class DiscountProduct(Product):

    def price_for(self, quantity):
        total = super().price_for(quantity)
        if quantity >= 5:
            return total * 0.9
        return total

    def discount(self, quantity):
        if quantity >= 5:
            return "10% for your total discount"
        return ""

# buy 2 get 1 free and every 3rd item is free
class ProductsOpportunity(Product):

    def price_for(self, quantity):
        free = quantity // 3
        return (quantity - free) * self.price

    def discount(self, quantity):
        free = quantity // 3
        if free > 0:
            return f"{free} free item(s)"
        return ""

# stores one line item in the cart (product + quantity)
class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def total(self):
        return self.product.price_for(self.quantity)


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity):
        self.items.append(CartItem(product, quantity))

    def subtotal(self):
        return sum(item.total() for item in self.items)


# catalog
catalog = {
    "1": Product("1", "Iphone", 600.00),
    "2": DiscountProduct("2", "Mac Tablets", 890.00),
    "3": ProductsOpportunity("3", "Computers", 1200.00),
}


# create an empty cart for the customer
shopping_cart = Cart()

# main loop: user keeps adding items until they type 'done'
while True:
    print("\nCATALOG:")
    for id, p in catalog.items():
        print(f"{id}: {p.name} - ${p.price}")

    choice = input("Choose item ID or 'done': ")
    if choice == "done":
        break

    if choice in catalog:
        quantity = int(input("Enter quantity: "))
        shopping_cart.add(catalog[choice], quantity)

# Receipt
print("\nRECEIPT")
subtotal = 0

for item in shopping_cart.items:
    p = item.product
    quantity = item.quantity
    total = item.total()
    subtotal += total

    print(f"{p.name} | Unit: ${p.price} | Quantity: {quantity} | Total: ${round(total,2)}")

    disc = p.discount(quantity)
    if disc:
        print("Discount:", disc)

tax = subtotal * 0.07
grand = subtotal + tax

print("Subtotal:", round(subtotal, 2))
print("Tax:", round(tax, 2))
print("Grand Total:", round(grand, 2))