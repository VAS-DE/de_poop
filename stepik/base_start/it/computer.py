
# VAS

class CPU:
    "Класс для описания процессоров"

    def __init__(self, name, fr ):
        self.name=name
        self.fr=fr

class Memory:
    "Класс для описания памяти"

    def __init__(self, name, volume=int ):
        self.name=name
        self.volume=volume

class MotherBoard:
    "Класс для описания материнских плат"

    def __init__(self, name, cpu=CPU, mem_slots=list[Memory] ):
        self.name=name
        self.cpu=cpu
        self.total_mem_slots=4
        self.mem_slots=mem_slots

    def get_config(self):
        return [
            f"Материнская плата: {self.name}",
            f"Центральный процессор: {self.cpu.name}, {self.cpu.fr}",
            f"Слотов памяти: {self.total_mem_slots}",
            f"Память: {'; '.join([f'{i.name} - {i.volume}' for i in self.mem_slots])}"
        ]

mem=Memory("G-skill Trident DDR4", 16)
cpu=CPU("Ryzen-7 5700G", 4.7) 


mb=MotherBoard("b550", cpu, [mem,mem])

print(mb.get_config())
