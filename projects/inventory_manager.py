"""Manage stock quantities in a small in-memory inventory."""
import argparse

class Inventory:
    def __init__(self):
        self.stock = {}

    def add(self, name, quantity):
        if not isinstance(name, str) or not name.strip() or type(quantity) is not int or quantity <= 0:
            raise ValueError('Invalid stock entry')
        self.stock[name] = self.stock.get(name, 0) + quantity

    def remove(self, name, quantity):
        if (not isinstance(name, str) or not name.strip() or
                type(quantity) is not int or quantity <= 0 or quantity > self.stock.get(name, 0)):
            raise ValueError('Insufficient stock or invalid quantity')
        self.stock[name] -= quantity

    def snapshot(self):
        return dict(self.stock)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--add', nargs=2, action='append', default=[], metavar=('NAME', 'QUANTITY'))
    parser.add_argument('--remove', nargs=2, action='append', default=[], metavar=('NAME', 'QUANTITY'))
    args = parser.parse_args()
    inventory = Inventory()
    for name, quantity in args.add:
        inventory.add(name, int(quantity))
    for name, quantity in args.remove:
        inventory.remove(name, int(quantity))
    print(inventory.snapshot())

if __name__ == '__main__':
    main()
