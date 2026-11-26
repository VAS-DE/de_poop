
# VAS

class StreamData:

    def create(self, fields, lst_values):
        if len(fields) != len(lst_values):
            return False
        for i in range(len(fields)):
            key = fields[i]
            value = lst_values[i]
            setattr(self, key, value)
        return True




strd = StreamData()
strd.create(['a', 'b'], [25, 28])


print(strd.__dict__)