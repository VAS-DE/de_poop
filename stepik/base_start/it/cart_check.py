
# VAS
from string import ascii_lowercase, digits

class CardCheck:
    CHARS_FOR_NAME = ascii_lowercase.upper() + digits 

    @classmethod
    def check_name(cls, name):
        name_upd = name.split(" ")
        if len(name_upd) != 2:
            return False
        for i in name:
            if i not in cls.CHARS_FOR_NAME and i != " ":
                return False
        return True

    @staticmethod
    def check_card_number(number):
        cnt=0
        for i in number:
            cnt+=1
            if cnt in [5,10,15] and i != "-":
                return False
            elif cnt not in [5,10,15] and i not in digits:
                return False
        return True




    def __init__(self, name, number):

        self.name = name if CardCheck.check_name(name) is True else None
        self.number = number if self.check_card_number(number) is True else None 



# admin = CardCheck("VYSOCHIN ALEXEY", "1234-5678-0000-9999")
# print(admin.__dict__)
# print(CardCheck.check_name("VYSOCHIN ALEXEY"))