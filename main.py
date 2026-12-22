
from dfs import dfs
from puzzle import GOAL_STATE, print_board

# ==========================================
# KONFIGURASI AWAL
# ==========================================

initial_state = (
    1, 2, 3,
    4, 5, 6,
    7, 0, 8
)


# ==========================================
# TAMPILAN PROGRAM
# ==========================================

print("=" * 40)
print("          8-PUZZLE SOLVER DFS")
print("=" * 40)

print("\nINITIAL STATE:")
print_board(initial_state)

print("\nGOAL STATE:")
print_board(GOAL_STATE)


# ==========================================
# MENJALANKAN ALGORITMA DFS
# ==========================================

path, nodes_discovered, nodes_expanded, max_stack_size = dfs(
    initial_state
)


# ==========================================
# MENAMPILKAN HASIL
# ==========================================

if path is not None:

    print("\nSOLUSI DITEMUKAN!")

    print("Jumlah langkah       :", len(path) - 1)
    print("State ditemukan      :", nodes_discovered)
    print("State diproses       :", nodes_expanded)
    print("Ukuran maksimum Stack:", max_stack_size)

    print("\nURUTAN PENYELESAIAN:")

    # Menampilkan maksimal 10 state pertama
    for step, state in enumerate(path[:10]):

        print(f"\nLangkah {step}:")
        print_board(state)

    # Menampilkan state terakhir jika jalurnya panjang
    if len(path) > 10:

        print("\n... langkah lainnya tidak ditampilkan ...")

        print(f"\nLangkah terakhir ({len(path) - 1}):")
        print_board(path[-1])

else:

    print("\nSOLUSI TIDAK DITEMUKAN.")

    print("State ditemukan      :", nodes_discovered)
    print("State diproses       :", nodes_expanded)
    print("Ukuran maksimum Stack:", max_stack_size)
