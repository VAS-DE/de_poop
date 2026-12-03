
# VAS


TYPE_OS = 1 # 1 - Windows; 2 - Linux


class Dialog:
    def __new__(cls, *args, **kvargs):
        osys = DialogWindows if TYPE_OS==1 else DialogLinux
        return super().__new__(osys)

    def __init__(self, name):
        self.name=name
class DialogWindows(Dialog):
    name_class = "DialogWindows"


class DialogLinux(Dialog):
    name_class = "DialogLinux"


dlg=Dialog('Omarchy')
print(dlg.name)
