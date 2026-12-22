
# puzzle.py

# Konfigurasi tujuan standar 8-Puzzle
GOAL_STATE = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)

# Urutan default perpindahan kotak kosong
DEFAULT_DIRECTIONS = [
    (-1, 0),  # Atas
    (1, 0),   # Bawah
    (0, -1),  # Kiri
    (0, 1)    # Kanan
]

def is_valid_state(state):
    """
    Memeriksa apakah konfigurasi papan valid.
    Papan harus berisi angka 0 sampai 8 tanpa duplikasi.
    """

    if len(state) != 9:
        return False

    return set(state) == set(range(9))


def print_board(state):
    """
    Menampilkan konfigurasi papan dalam bentuk 3x3.
    Angka 0 ditampilkan sebagai kotak kosong.
    """

    for i in range(0, 9, 3):
        row = state[i:i + 3]

        for value in row:
            if value == 0:
                print("   ", end="")
            else:
                print(f"{value:2} ", end="")

        print()



def get_neighbors(state, directions=None):
    """
    Menghasilkan semua state baru yang dapat dicapai
    melalui satu perpindahan ubin yang valid.

    Parameter:
    - state: konfigurasi papan saat ini.
    - directions: urutan arah perpindahan kotak kosong.
      Jika tidak diberikan, menggunakan urutan default.
    """

    if not is_valid_state(state):
        raise ValueError("State tidak valid!")

    if directions is None:
        directions = DEFAULT_DIRECTIONS

    neighbors = []

    # Mencari posisi kotak kosong (0)
    blank_index = state.index(0)

    # Mengubah indeks menjadi koordinat baris dan kolom
    row = blank_index // 3
    col = blank_index % 3

    for dr, dc in directions:

        new_row = row + dr
        new_col = col + dc

        # Memastikan posisi baru masih berada di papan
        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_index = new_row * 3 + new_col

            # Membuat salinan state
            new_state = list(state)

            # Menukar kotak kosong dengan ubin tetangganya
            new_state[blank_index], new_state[new_index] = (
                new_state[new_index],
                new_state[blank_index]
            )

            neighbors.append(tuple(new_state))

    return neighbors



def count_inversions(state):
    """
    Menghitung jumlah inversi.
    Angka 0 (kotak kosong) tidak dihitung.
    """

    numbers = [value for value in state if value != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):

            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions


def is_solvable(initial_state, goal_state=GOAL_STATE):
    """
    Memeriksa apakah initial state dapat mencapai goal state.

    Untuk papan 3x3, kedua konfigurasi harus memiliki
    paritas inversi yang sama.
    """

    if not is_valid_state(initial_state):
        return False

    if not is_valid_state(goal_state):
        return False

    initial_inversions = count_inversions(initial_state)
    goal_inversions = count_inversions(goal_state)

    return initial_inversions % 2 == goal_inversions % 2
