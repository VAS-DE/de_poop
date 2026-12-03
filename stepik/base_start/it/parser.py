

# VAS

class Factory():

    @classmethod
    def build_sequence(self):
        self.fac_lst=[]
        return self.fac_lst

    @classmethod
    def build_number(self, string=str):
        return int(string)


class Loader:
    @staticmethod
    def parse_format(string, factory):
        seq = factory.build_sequence()
        for sub in string.split(","):
            item = factory.build_number(sub)
            seq.append(item)

        return seq


ld = Loader()
# эти строчки не менять!
res = Loader.parse_format("1, 2, 3, -5, 10", Factory)




