
class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.customer_count += 1

        total = 0.0

        for p, a in zip(product, amount):
            total += self.price_map[p] * a

        if self.customer_count % self.n == 0:
            total *= (100 - self.discount) / 100.0

        return total
