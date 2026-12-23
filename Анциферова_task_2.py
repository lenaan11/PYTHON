import random

# функция хеширования. превращает строку в номер ячейки табл
def my_hash(text, size):
    h = 5381    # начальное знач
    for ch in text:
        h = h * 33 + ord(ch)    # обновление хеша с учетом симв
    return h % size    # номер ячейки от 0 до size - 1

class HashTable:
    # создание табл заданнго размера
    def __init__(self, size):
        self.size = size
        self.buckets = [[] for _ in range(size)]    # пустые списки для хранения эл
   
    # добавл эл в хеш-табл
    def insert(self, key):
        idx = my_hash(key, self.size)   # вычисл номер ячейки
        if key not in self.buckets[idx]:    # проверка, нет ли такого эл
            self.buckets[idx].append(key)   # добавл эл в ячейку

    # проверка наличия эл в табл
    def __contains__(self, key):
        idx = my_hash(key, self.size)
        return key in self.buckets[idx]

    # итератор для перебора ячеек табл
    def __iter__(self):
        self._idx = 0
        return self

    # получение след ячейки при переборе
    def __next__(self):
        if self._idx >= self.size:
            raise StopIteration
        
        length = len(self.buckets[self._idx])   # счет кол-ва эл в ячейке
        self._idx += 1  # переход к след ячейке
        return length

# ф-я создания случайной строки длины m
def random_string(m):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    res = ""
    for _ in range(m):
        res += random.choice(chars)
    return res

ht_test = HashTable(29)
ht_test.insert("cat")
ht_test.insert("act")
print("cat in ht_test:", "cat" in ht_test)
print("dog in ht_test:", "dog" in ht_test)

N = 29
m = 8
ht = HashTable(N)

words = set()
while len(words) < N * N:
    words.add(random_string(m))

for w in words:
    ht.insert(w)

lengths = list(ht)
print("Длины цепочек:", lengths)
print("min:", min(lengths), "max:", max(lengths), "пустых ячеек", lengths.count(0))