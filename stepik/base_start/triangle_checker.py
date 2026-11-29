
# VAS


class TriangleChecker:

    def __init__(self, a, b, c):
        self.a=a
        self.b=b
        self.c=c

    def is_triangle(self):
        types= (type(1), type(1.1))
        for i in (self.a, self.b, self.c):
            if type(i) not in types:
                return 1
            elif i <= 0.0: 
                return 1
        if self.a+self.b>self.c and self.a+self.c>self.b and self.b+self.c>self.a:
            return 3
        else:
            return 2

a=3.0
b=4.0
c=5.0


tr = TriangleChecker(a,b,c)
print(tr.is_triangle())