
# dfs.py

from puzzle import GOAL_STATE, get_neighbors, is_solvable


def reconstruct_path(parent, goal_state):
    """
    Merekonstruksi jalur solusi dari goal state
    kembali ke initial state menggunakan parent dictionary.
    """

    path = []
    current_state = goal_state

    while current_state is not None:
        path.append(current_state)
        current_state = parent[current_state]

    # Membalik urutan agar dimulai dari initial state
    path.reverse()

    return path


def dfs(initial_state, goal_state=GOAL_STATE):
    """
    Menyelesaikan 8-Puzzle menggunakan Iterative DFS.

    Mengembalikan:
    - path             : urutan state solusi
    - nodes_visited    : jumlah state yang diproses
    - max_stack_size   : ukuran maksimum stack
    """

    # Memeriksa apakah puzzle memiliki solusi
    if not is_solvable(initial_state, goal_state):
        return None, 0, 0

    # Inisialisasi Stack
    stack = [initial_state]

    # Menyimpan state yang sudah ditemukan
    visited = {initial_state}

    # Menyimpan hubungan state dengan parent-nya
    parent = {initial_state: None}

    # Statistik pencarian
    nodes_visited = 0
    max_stack_size = 1

    # Proses pencarian selama Stack tidak kosong
    while stack:

        # Mengambil state paling atas (LIFO)
        current_state = stack.pop()

        # Menghitung state yang diproses
        nodes_visited += 1

        # Memeriksa apakah goal sudah ditemukan
        if current_state == goal_state:

            path = reconstruct_path(parent, goal_state)

            return path, nodes_visited, max_stack_size

        # Menghasilkan seluruh kemungkinan perpindahan
        neighbors = get_neighbors(current_state)

        for neighbor in neighbors:

            # Menghindari state yang sudah pernah ditemukan
            if neighbor not in visited:

                # Tandai sebagai state yang sudah ditemukan
                visited.add(neighbor)

                # Simpan hubungan dengan parent
                parent[neighbor] = current_state

                # Masukkan state ke Stack
                stack.append(neighbor)

        # Memperbarui ukuran maksimum Stack
        max_stack_size = max(max_stack_size, len(stack))

    # Jika Stack kosong dan goal tidak ditemukan
    return None, nodes_visited, max_stack_size
