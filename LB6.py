class Figure:
    def __init__(self, a, b, c): #определение сторон фигуры
        self.a = a
        self.b = b
        self.c = c

    def volume(self): #вычисление объема фигуры
        return self.a * self.b * self.c

    def __sub__(self, other: object): #вычитание объемов двух фигур
        if type(self) is not type(other): #проверка на принадлежность к одному классу
            raise TypeError(f'Оба объекта должны принадлежать одному классу: ')
        return self.volume() - other.volume()


class HollowFigure(Figure): #наследующий класс полых фигур
    def __init__(self, a, b, c, d): #определение размера полости
        super().__init__(a, b, c)
        self.d = d

    def volume(self): #нахождение объема полой фигуры
        outer_volume = super().volume() #вычисление полного объема
        inner_volume = (self.a - self.d) * (self.b - self.d) * (self.c - self.d) #вычисление объема полости
        return outer_volume - inner_volume

    def __sub__(self, other): #вычитание объемов двух полых фигур
        if type(self) is not type(other):
            raise TypeError(f'Оба объекта должны принадлежать одному классу: ')
        new_a = self.a - other.a
        new_b = self.b - other.b
        new_c = self.c - other.c
        new_d = abs(self.d - other.d)
        if new_d >= min(new_a, new_b, new_c):
            new_d = min(new_a, new_b, new_c) * 0.5
        return self.volume() - other.volume()


class FigureArray(Figure): #наследующий класс массивов фигур
    def __init__(self, a, b, c, count): #определение размеров и количества фигур в массиве
        super().__init__(a, b, c)
        self.count = count
        self.figures = [Figure(a, b, c) for _ in range(count)]

    def volume(self): #определение объема каждой фигуры в массиве
        return sum(fig.volume() for fig in self.figures)

    def __sub__(self, other: object): #вычитание суммарного объема фигур одного массива из другого
        if type(self) is not type(other):
            raise TypeError(f'Оба объекта должны принадлежать одному классу: ')
        return self.volume() - other.volume()


f1 = Figure(1, 5, 6)
f2 = Figure(2, 3, 4)
print('Объем 1 фигуры ', f1.volume())
print('Объем 2 фигуры ', f2.volume())
print('V1 - V2 ', f1 - f2)

h1 = HollowFigure(10, 8, 6, 2)
h2 = HollowFigure(6, 5, 4, 1)
print('Объем 1 полой фигуры ', h1.volume())
print('Объем 2 полой фигуры ', h2.volume())
print('Vh1 - Vh2 ', h1 - h2)

arr1 = FigureArray(2, 3, 4, count=5)
arr2 = FigureArray(2, 3, 4, count=2)
print('Общий объем 1 массива ', arr1.volume())
print('Общий объем 2 массива ', arr2.volume())
print('Varr1 - Varr2', arr1 - arr2)