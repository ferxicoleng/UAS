
from puzzle import get_neighbors

initial_state = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)

order_a = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

order_b = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0)
]

print("URUTAN A:")
for state in get_neighbors(initial_state, order_a):
    print(state)

print("\nURUTAN B:")
for state in get_neighbors(initial_state, order_b):
    print(state)

print("\nURUTAN DEFAULT:")
for state in get_neighbors(initial_state):
    print(state)
