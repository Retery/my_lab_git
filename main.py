from random import choice
from typing import List, Tuple
from enum import Enum

class ConnectionType(Enum):
    tire = 1   # шина
    ring = 2   # кольцо
    star = 3   # звезда

def is_full_connected (v: int, r: int, links: List[Tuple[int, int]]):
    edge  = [0] * v

    for i, j in links:
        edge [i - 1] += 1
        edge [j - 1] += 1

    for count in edge:
        if count != v - 1:
            return False
    return True

def connection_type (v: int, r: int, links: List[Tuple[int, int]]) -> ConnectionType:
    edge = [0] * v

    for i, j in links:
        edge[i - 1] += 1
        edge[j - 1] += 1

    if v == r + 1 and edge.count(1) == 2 and edge.count(2) == r-1:
        return ConnectionType.tire

    if v == r and edge.count(2) == v:
        return ConnectionType.ring

    if v == r + 1 and edge.count(r) == 1 and edge.count(1) == r:
        return ConnectionType.star

    return None

print("1 - Определить, является ли заданная сеть полносвязаной")
print("2 - Определить, к какому типу неполносвязных сетей относится сеть")

choice = input("Выберите пункт: ")

v, r = map(int, input("Введите количество вершин и рёбер через пробел: ").split())

links = []
print("Введите рёбра (по два числа через пробел):")
for _ in range(r):
    i, j = map(int, input().split())
    links.append((i, j))

if choice == "1":
    if is_full_connected(v, r, links):
        print("Сеть полносвязная")
    else:
        print("Сеть не полносвязная")

elif choice == "2":
    topo = connection_type(v, r, links)
    print("Тип топологии:", topo.name)