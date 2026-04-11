

class Product:
    def __init__(self, id, category, name, price, amount):
        self.id = id
        self.category = category
        self.name = name
        self.price = price
        self.amount = amount

    def is_low(self, border=10):
       return self.amount < border