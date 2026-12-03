

# VAS
class SingletonFive:
    cnt = 0
    __instanse=None

    def __new__(cls, *args, **kvargs):
        cls.cnt +=1
        if cls.cnt == 5:
            cls.__instanse = super().__new__(cls)
            return cls.__instanse
        elif cls.cnt > 5:
            return cls.__instanse
        return super().__new__(cls)

    def __init__(self, name):
        self.name=name


objs = [SingletonFive(str(n)) for n in range(10)] # эту строчку не менять