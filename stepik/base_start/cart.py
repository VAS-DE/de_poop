
# VAS

class Product:

    def __init__(self, name, price):
        self.name=name
        self.price =price

class Table(Product):
    pass

class TV(Product):
    pass

class Notebook(Product):
    pass

class Cup(Product):
    pass

class Cart:

    def __init__(self):
        self.goods= []

    def add(self, gd):
        self.goods.append(gd)

    def remove(self, indx):
        del self.goods[indx]

    def get_list(self):
        return [f"{x.name}: {x.price}" for x in self.goods]


    
cart=Cart()

gd=TV("Samsung", 111000)
cart.add(gd)
gd=TV("LG", 121000)
cart.add(gd)
gd=Table("Стол из массива", 11000)
cart.add(gd)
gd=Notebook("ASUS", 75000)
cart.add(gd)
gd=Notebook("Aser", 75000)
cart.add(gd)
gd=Cup("Glass", 750)
cart.add(gd)

