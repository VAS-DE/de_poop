

# VAS


class ListObject:

    def __init__(self,data):
        self.data = data
        self.next_obj = None


    def link(self, obj):
        self.next_obj=obj


lst_obj = []
with open("/home/vas/Projects/Code/de_poop/stepik/base_start/it/data_text.txt", "r", encoding="utf-8") as lst_in: 
    for i in lst_in:
        lst_obj.append(ListObject(i))
head_obj=lst_obj[0]
len_ob=len(lst_obj)
for i, j in enumerate(lst_obj):
    if len_ob != i+1:
        j.link(lst_obj[i+1])


[print(x.__dict__) for x in lst_obj]  