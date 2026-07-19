class ReverseIterator:

    def __init__(self, lst: list):
        self.lst = lst
        self.index = len(lst) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:  # Если дошли до начала
            raise StopIteration  # Остановить итерацию
        element = self.lst[self.index]  # Берём элемент по индексу
        self.index -= 1  # Уменьшаем индекс (двигаемся назад)
        return element


obj = ReverseIterator([1, 2, 3, 4])



class FileLineIterator:

    def __init__(self, file_path):
        self.file_path = file_path
        self.file = None

    def __iter__(self):
        self.file = open(self.file_path, 'r')
        return self
    
    def __next__(self):
        line = self.file.readline()

        if line == '':
            self.file.close()
            raise StopIteration
        return line.strip()
    

# iterator = FileLineIterator("5_day/test.txt")
# for line in iterator:
#     print(line)


def test(limit: int):
    a = 0
    b = 1

    while a <= limit:
        yield a
        a, b = b, a + b

# fib = test(14)
# print(next(fib))  # 0
# print(next(fib))  # 0
# print(next(fib))  # 1
# print(next(fib))  # 1
# print(next(fib))  # 2
# print(next(fib))  # 3
# print(next(fib))  # 1
# print(next(fib))  # 1
# print(next(fib))  # 2
# print(next(fib))  # 3

def range_generator(start, stop, step):
    for el in range(start, stop, step):
        yield el

gen = range_generator(0, 10, 2)
print(list(gen))  # [0, 2, 4, 6, 8]

gen2 = range_generator(10, 0, -2)
print(list(gen2))  # [10, 8, 6, 4, 2]