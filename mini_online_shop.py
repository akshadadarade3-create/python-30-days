# Build a mini online shop: Product (name, price, stock), Cart (add, remove, total), Customer (owns a cart), and 
# a checkout that reduces stock and blocks out-of-stock purchases 
import json
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
    def reduce_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            return True
        return False
    def __str__(self):
        return f"{self.name} - ₹{self.price} (Stock: {self.stock})"

class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        current_quantity = 0
        if product.name in self.items:
            current_quantity = self.items[product.name]["quantity"]

        if current_quantity + quantity > product.stock:
            print("Not enough stock available.")
            return

        if product.name in self.items:
            self.items[product.name]["quantity"] += quantity
        else:
            self.items[product.name] = {"product": product,"quantity": quantity }
        print(product.name, "added to cart.")

    def remove_product(self, product_name):
        if product_name in self.items:
            del self.items[product_name]
            print(product_name, "removed from cart.")
        else:
            print("Product not found in cart.")

    def total(self):
        amount = 0
        for item in self.items.values():
            product = item["product"]
            quantity = item["quantity"]
            amount += product.price * quantity
        return amount

    def apply_discount(self, code):
        discounts = { "SAVE10": 10,"SAVE20": 20 }

        if code in discounts:
            discount = discounts[code]
            amount = self.total()
            discounted_amount = amount - (amount * discount / 100)
            print(discount, "% discount applied!")
            return discounted_amount
        print("Invalid discount code.")
        return self.total()
class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = Cart()

class Checkout:
    def checkout(self, customer, discount_code=None):
        cart = customer.cart
        if not cart.items:
            print("Your cart is empty.")
            return

        for item in cart.items.values():
            product = item["product"]
            quantity = item["quantity"]

            if quantity > product.stock:
                print("Not enough stock for", product.name)
                return
        amount = cart.total()
        if discount_code:
            amount = cart.apply_discount(discount_code)
        
        for item in cart.items.values():
            product = item["product"]
            quantity = item["quantity"]
            product.reduce_stock(quantity)

        print("\nCheckout successful!")
        print("Customer:", customer.name)
        print("Final amount: ₹", amount)
        cart.items.clear()

def save_shop(products, customer):
    data = {
        "products": [
            {"name": product.name,"price": product.price,"stock": product.stock }
            for product in products
        ],
        "customer": customer.name,
        "cart": {name: item["quantity"]
                 for name, item in customer.cart.items.items()
        }
    }
    with open("shop_data.json", "w") as file:
        json.dump(data, file, indent=4)
    print("\nShop data saved.")

laptop = Product("Laptop", 50000, 3)
phone = Product("Phone", 20000, 2)

customer = Customer("Akshada")

customer.cart.add_product(laptop, 1)
customer.cart.add_product(phone, 2)

print("\nCart Total: ₹", customer.cart.total())

save_shop([laptop, phone], customer)

checkout = Checkout()
checkout.checkout(customer, "SAVE10")

print("\nRemaining Stock:")
for product in [laptop, phone]:
    print(product)
