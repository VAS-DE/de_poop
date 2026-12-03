

# VAS
import random

class Cell:
    "Клетка игрового поля"
    def __init__(self, around_mines=int, mine=bool):
        self.around_mines=around_mines
        self.mine=mine
        self.fl_open=False

    def cell_item(self):
        if self.mine is True:
            return f"*"
        elif self.fl_open==False:
            return f"#"

class GamePole:
    "Игровое поле минера"
    def __init__(self, N, M):
        self.N=N
        self.M=M

        self.init()

    def init(self):
        self.pole=self.pole_generator()
        self.cnt_around_mines()

    def miner_generator(self):
        lst_mines=[]
        while len(lst_mines) < self.M:
            dice = random.randint(1, self.N**2)
            if dice not in lst_mines:
                lst_mines.append(dice)
        return lst_mines

    def pole_generator(self):
        mines = self.miner_generator()
        mines.sort()
        cnt = 1
        pole = []
        for i in range(self.N):
            lst=[]
            for j in range(self.N):
                if cnt in mines:
                    lst.append(Cell(1,True))
                else:    
                    lst.append(Cell(1,False))
                cnt+=1
            pole.append(lst)
        return pole

    def cnt_around_mines(self):
        # Смещения для проверки всех 8 соседей вокруг клетки
        offsets = [(-1, -1), (-1, 0), (-1, 1),
                   (0, -1),           (0, 1),
                   (1, -1),  (1, 0),  (1, 1)]
        
        for r in range(self.N):
            for c in range(self.N):
                if not self.pole[r][c].mine:
                    mines_count = 0
                    for dr, dc in offsets:
                        nr, nc = r + dr, c + dc
                        # Проверяем, что сосед не выходит за границы поля
                        if 0 <= nr < self.N and 0 <= nc < self.N:
                            if self.pole[nr][nc].mine:
                                mines_count += 1
                    self.pole[r][c].around_mines = mines_count

    def show(self):
        # [print([y.__dict__ for y in x]) for x in self.pole]
        return [[f"{y.cell_item()} " for y in x] for x in self.pole]

pole_game=GamePole(10,12)

print(pole_game.show())

