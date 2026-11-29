
# VAS
import random

# class Figure:
#     type_fig = "ellipse"
#     color = "red"

class Line:

    def __init__(self, a=0, b=0, c=0, d=0):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.sp=(self.a, self.b)
        self.ep=(self.c, self.d)
class Rect:

    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.sp=(self.a, self.b)
        self.ep=(self.c, self.d)
class Ellipse:

    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.sp=(self.a, self.b)
        self.ep=(self.c, self.d)

elements=[]
items = (1,2,3)

for i in range(217):
    choise = random.choice(items)
    a=random.randint(0, 10**18)
    b=random.randint(0, 10**18)
    c=random.randint(0, 10**18)
    d=random.randint(0, 10**18)

    if choise == 1:
        elements.append(Line())
    elif choise == 2:
        elements.append(Rect(a,b,c,d))
    elif choise == 3:
        elements.append(Ellipse(a,b,c,d))


print(elements[1])