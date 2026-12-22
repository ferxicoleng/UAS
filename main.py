
# main.py

from puzzle import print_board, GOAL_STATE
from dfs import dfs


# Konfigurasi awal
initial_state = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)


print("================================")
print("       8-PUZZLE SOLVER DFS")
print("================================")

print("\nINITIAL STATE:")
print_board(initial_state)

print("\nGOAL STATE:")
print_board(GOAL_STATE)


# Menjalankan DFS
path, nodes_discovered, nodes_expanded, max_stack_size = dfs(initial_state)


if path is not None:

    print("\nSOLUSI DITEMUKAN!")

    print("Jumlah langkah:", len(path) - 1)
    print("State ditemukan:", nodes_discovered)
    print("State diproses:", nodes_expanded)
    print("Ukuran maksimum Stack:", max_stack_size)

    print("\nURUTAN PENYELESAIAN:")

    # Tampilkan maksimal 10 langkah pertama
    print("\nURUTAN PENYELESAIAN:")

    for step, state in enumerate(path[:10]):

        print(f"\nLangkah {step}:")
        print_board(state)

    # Tampilkan konfigurasi tujuan
    if len(path) > 10:
        print("\n... langkah lainnya tidak ditampilkan ...")

        print(f"\nLangkah terakhir ({len(path) - 1}):")
        print_board(path[-1])

else:

    print("\nSOLUSI TIDAK DITEMUKAN.")

    print("State ditemukan:", nodes_discovered)
    print("State diproses:", nodes_expanded)
    print("Ukuran maksimum Stack:", max_stack_size)
