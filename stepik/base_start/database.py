
# VAS

class DataBase:
    lst_data = []
    FIELDS = ('id', 'name', 'old', 'salary')

    def insert(self, data):
          for line in data:    
                line_upd = line.strip().split(" ")
                self.lst_data.append({self.FIELDS[0]: line_upd[0]
                                      , self.FIELDS[1]: line_upd[1]
                                      , self.FIELDS[2]: line_upd[2]
                                      , self.FIELDS[3]: line_upd[3]})

    def select(self, a, b):
        lst_add = []
        for i in range(len(self.lst_data)):
             if i >= a and i <= b:
                  lst_add.append(self.lst_data[i])
        return lst_add

db_stepik=DataBase()

with open("/home/vas/Projects/Code/de_poop/stepik/base_start/data_id.txt", "r", encoding="utf-8") as lst_in: 
    db_stepik.insert(lst_in)

print(db_stepik.lst_data)
    # for line in f:    
        # line_upd = line.strip().split(" ")
        # {"id": line_upd[0], "name":line_upd[1], "old":line_upd[2], "salary":line_upd[3]}


