
# VAS

class Graph:
    LIMIT_Y = [0, 10]

    def set_data(self, data):
        self.data=data

    def draw(self):
        result = f""
        for i in self.data:
            if i <= Graph.LIMIT_Y[1] and i >= Graph.LIMIT_Y[0]:
                result+=f"{i} "
        print(result)

graph_1 = Graph()
graph_1.set_data([10, -5, 100, 20, 0, 80, 45, 2, 5, 7])
graph_1.draw()