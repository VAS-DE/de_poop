
# VAS

class Point:

    # def __new__(cls):
    #     cls.pp=super().__new__(cls)
    #     return cls.pp

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def clone(self):
        return Point(self.x, self.y)

pt=Point(5,5)
pt_clone = pt.clone()
