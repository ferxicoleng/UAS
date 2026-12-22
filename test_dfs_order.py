
from dfs import dfs
from puzzle import GOAL_STATE

initial_state = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)

order_a = [
    (-1, 0),  # Atas
    (1, 0),   # Bawah
    (0, -1),  # Kiri
    (0, 1)    # Kanan
]

order_b = [
    (0, 1),   # Kanan
    (0, -1),  # Kiri
    (1, 0),   # Bawah
    (-1, 0)   # Atas
]

test_cases = [
    ("Urutan A", order_a),
    ("Urutan B", order_b),
    ("Default", None)
]

for name, directions in test_cases:
    print(f"\n===== {name} =====")

    if directions is None:
        result = dfs(initial_state)
    else:
        result = dfs(initial_state, directions=directions)

    path, discovered, expanded, max_stack = result

    print("Status:", "Berhasil" if path else "Gagal")
    print("State ditemukan:", discovered)
    print("State diproses:", expanded)
    print("Maksimum Stack:", max_stack)
    print("Panjang solusi:", len(path) - 1 if path else None)
