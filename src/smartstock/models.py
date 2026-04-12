from datetime import datetime

class Product:
    """
    Represents a product in a warehouse management system.

    Attributes:
        id: Unique identifier of the product.
        category: Category that product belongs.
        name: Name of the product.
        price: Price of the product.
    """
    def __init__(self, id, category, name, price):
        self.id = id
        self.category = category
        self.name = name
        self.price = price

    def is_low(self, current_amount, border=10):
        """
        Examine the amount of resource is below given range and returns decision that amount is low or no.

        Args:
            current_amount: current amount of product.
            border: the amount of product that is considering as low.

        Returns:
            Bool (True / False) representing that amount of product is low or no.
        """
        return current_amount < border

class Warehouse:
    """
    Represents a warehouse and their managemnet system.

    Attributes:
        name: Name of the warehouse.
        location: Location of the warehouse.
        products: Dictionary storing products as {product.id: (product, amount)}.
    """
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.products = {}

    def add_product(self, product, amount):
        """
        Add product to resources of the warehouse.

        Args:
            product: Product that we want to add to the warehouse.
            amount: Amount of product that we want to add or modify amount of product that we added.

        Returns:
            None
        """
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            self.products[product.id] = (product, amount + prev_amount)
        else:
            self.products[product.id] = (product, amount)
    def get_stock_report(self):
        """
        Goes through all the products in stock and returns a list of those that are low, those for which is_low() returns True.

        Args:
            None.

        Returns:
            List of products for which is_low() returns True - amount is low.
        """
        low = list()
        for id, (product, amount) in self.products.items():
            if product.is_low(amount):
                low.append(product)
        return low

    def remove_product(self, product, amount):
        """
        Removes a given amount of product from warehouse stock.
        Deletes the product entry if the remaining amount reaches zero.

        Args:
            product: Product object to remove from stock.
            amount: Amount of product that we want to remove.

        Returns:
            Error message string if product doesn't exist or amount is insufficient, None otherwise.
        """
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
    """
    Represents alert event that is created when product amount is low enough

    Attributes:
        product: Product that amount is low.
        threshold: Amount that determine when product amount is low.
        triggered_at: Date of the alert event.
    """
    def __init__(self, product, threshold):
        self.triggered_at = datetime.now()
        self.product = product
        self.threshold = threshold

    def send_notification(self):
        """
        Display information about occured alert event.

        Args:
            None.

        Returns:
            Message string that contains information about alert event: product's name, threshold range and date of event.
        """
        return f'Amount of {self.product.name} is lower than {self.threshold}, date: {self.triggered_at}'


class Customer:
    """
    Represents information about customer.

    Attributes:
        name: Name of the customer.
        surname: Surname of the customer.
        sex: Sex of the customer.
        phone_number: Customer's phone number.
        address: Customer's address.
    """
    def __init__(self, name, surname, sex, phone_number, address):
        self.name = name
        self.surname = surname
        self.sex = sex
        self.phone_number = phone_number
        self.address = address

class Order:
    """
    Represents ordering system in warehouse management.

    Attributes:
        customer: Customer object with data.
        status: Current status of the order.
        products: Dictionary storing products as {product.id: (product, amount)}.
        date: Date of the order.
    """
    def __init__(self, customer, status = 'pending'):
        self.customer = customer
        self.status = status
        self.products = {}
        self.date = datetime.now()

    def calculate_total(self):
        """
        Calculate total price of the order.

        Args:
            None.

        Returns:
            Total price of the order.
        """
        total = 0

        for id, (product, amount) in self.products.items():
            total += product.price * amount

        return total

    def update_status(self, status):
        """
        Update current status of the order.

        Args:
            status: Status that we want to assign to the order.

        Returns:
            Status that we assigned.
        """
        self.status = status
        return status

    def add_product(self, product, amount):
        """
        Add a specific quantity of product to the order.

        Args:
            product: Product that we want to add to the order.
            amount: Amount of product that we want to add or modify amount of product that we added.

        Returns:
            None.
        """
        if product.id in self.products:
            prev_amount = self.products[product.id][1]
            self.products[product.id] = (product, amount + prev_amount)
        else:
            self.products[product.id] = (product, amount)

    def remove_product(self, product, amount):
        """
        Removes a given amount of product from order.
        Deletes the product entry if the remaining amount reaches zero.

        Args:
            product: Product object to remove from stock.
            amount: Amount of product that we want to remove.

        Returns:
            Error message string if product has not been added or amount is insufficient, None otherwise.
        """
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