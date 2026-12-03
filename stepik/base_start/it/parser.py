

# VAS

class Factory():

    def build_sequence(self):
        self.fac_lst=[]
        return self.fac_lst
    
    def build_number(self, string=str):
        return float(string)



class Loader:
    def parse_format(self, string, factory):
        seq = factory.build_sequence()
        for sub in string.split(","):
            item = factory.build_number(sub)
            seq.append(item)

        return seq

ld = Loader()
res = ld.parse_format("4, 5, -6.5", Factory())


