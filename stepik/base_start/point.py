
# VAS

class Point:

    def __init__(self, x, y, color='black'):
        self.x = x
        self.y = y
        self.color = color

x = 1
y = 1
points = []
for i in range(1000):
    p = Point(x, y)
    x+=2
    y+=2
    points.append(p)
points[1].color='yellow'
