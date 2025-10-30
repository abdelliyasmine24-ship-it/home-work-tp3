
# OCP - Open/Closed Principle

class Discount:
    def __init__(self, price):
        self.price = price

    def apply_discount(self):
        return self.price


class VIPDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.8


class FirstTimeCustomerDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.9


if __name__ == '__main__':
    price = 1000
    print('VIP:', VIPDiscount(price).apply_discount())
    print('First time:', FirstTimeCustomerDiscount(price).apply_discount())
