from datetime import datetime

class Product:
    def __init__(self, id, category, name, price):
        self.id = id
        self.category = category
        self.name = name
        self.price = price

    def is_low(self, current_amount, border=10):
       return current_amount < border

class Warehouse:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.products = {}

    def add_product(self, product, amount):
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            self.products[product.id] = (product, amount + prev_amount)
        else:
            self.products[product.id] = (product, amount)
    def get_stock_report(self):
        low = list()
        for id, (product, amount) in self.products.items():
            if product.is_low(amount):
                low.append(product)
        return low

    def remove_product(self, product, amount):
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            if prev_amount < amount:
                return f"Error, we don't have enough pieces of the product in stock"
            elif prev_amount - amount == 0:
                del self.products[product.id]
            else:
                prev_amount = self.products[product.id][1]
                self.products[product.id] = (product, prev_amount - amount)
        else:
            return f"Error, in this warehouse product {product} doesn't exists"

class StockAlert:
    def __init__(self, product, threshold):
        self.triggered_at = datetime.now()
        self.product = product
        self.threshold = threshold

    def send_notification(self):
        return f'Amount of {self.product.name} is lower than {self.threshold}, date: {self.triggered_at}'


class Customer:
    def __init__(self, name, surname, sex, phone_number, address):
        self.name = name
        self.surname = surname
        self.sex = sex
        self.phone_number = phone_number
        self.address = address

class Order:
    def __init__(self, customer, status = 'pending'):
        self.customer = customer
        self.status = status
        self.products = {}
        self.date = datetime.now()

    def calculate_total(self):
        total = 0

        for id, (product, amount) in self.products.items():
            total += product.price * amount

        return total

    def update_status(self, status):
        self.status = status
        return status

    def add_product(self, product, amount):
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            self.products[product.id] = (product, amount + prev_amount)
        else:
            self.products[product.id] = (product, amount)

    def remove_product(self, product, amount):
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            if prev_amount < amount:
                return f"Error, You didn't add that amount of product to the order"
            elif prev_amount - amount == 0:
                del self.products[product.id]
            else:
                prev_amount = self.products[product.id][1]
                self.products[product.id] = (product, prev_amount - amount)
        else:
            return f"Error,the product {product} has not been added to this order before"