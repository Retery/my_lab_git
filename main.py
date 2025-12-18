from typing import List, Tuple
from enum import Enum

class ConnectionType(Enum):
    tire = 1   # шина
    ring = 2   # кольцо
    star = 3   # звезда

def is_full_connected (v: int, r: int, links: List[Tuple[int, int]]):
    edge = [0] * v

    for i, j in links:
        edge[i - 1] += 1
        edge[j - 1] += 1

    for count in edge:
        if count != v - 1:
            return False
    return True

def connection_type (v: int, r: int, links: List[Tuple[int, int]]):
    return False

Test = is_full_connected(4,6,[(1,2), (2,3), (1,3), (1,4),(4,2),(4,3)])
print(Test)
