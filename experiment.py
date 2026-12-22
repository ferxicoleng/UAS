
# experiment.py

import csv
import time
import tracemalloc

from dfs import dfs
from puzzle import GOAL_STATE


# Konfigurasi pengujian
TEST_CASES = [
    {
        "name": "Goal State",
        "initial_state": GOAL_STATE
    },
    {
        "name": "Satu Langkah",
        "initial_state": (
            1, 2, 3,
            4, 5, 6,
            7, 0, 8
        )
    },
    {
        "name": "Dua Langkah",
        "initial_state": (
            1, 2, 3,
            4, 0, 6,
            7, 5, 8
        )
    },
    {
        "name": "Konfigurasi Menantang",
        "initial_state": (
            1, 3, 6,
            5, 0, 2,
            4, 7, 8
        )
    }
]

# Jumlah pengulangan pengukuran waktu
REPETITIONS = 3


def run_experiment():
    results = []

    print("=" * 65)
    print("EKSPERIMEN PERFORMA 8-PUZZLE - ITERATIVE DFS")
    print("=" * 65)

    for case in TEST_CASES:

        print(f"\nMenguji: {case['name']}")

        initial_state = case["initial_state"]

        # Pengukuran waktu tanpa tracemalloc
        execution_times = []

        for _ in range(REPETITIONS):

            start_time = time.perf_counter()

            path, discovered, expanded, max_stack = dfs(
                initial_state
            )

            end_time = time.perf_counter()

            execution_times.append(end_time - start_time)

        average_time = sum(execution_times) / REPETITIONS

        # Pengukuran memori secara terpisah
        tracemalloc.start()

        dfs(initial_state)

        current_memory, peak_memory = tracemalloc.get_traced_memory()

        tracemalloc.stop()

        # Menghitung panjang solusi
        if path is not None:
            solution_length = len(path) - 1
            status = "Berhasil"
        else:
            solution_length = None
            status = "Tidak ditemukan"

        result = {
            "scenario": case["name"],
            "status": status,
            "execution_time_ms": average_time * 1000,
            "nodes_discovered": discovered,
            "nodes_expanded": expanded,
            "max_stack_size": max_stack,
            "solution_length": solution_length,
            "peak_memory_kb": peak_memory / 1024
        }

        results.append(result)

        print("Status              :", status)
        print(f"Waktu rata-rata     : {average_time * 1000:.4f} ms")
        print("State ditemukan    :", discovered)
        print("State diproses      :", expanded)
        print("Maksimum Stack      :", max_stack)
        print("Panjang solusi      :", solution_length)
        print(f"Peak memory         : {peak_memory / 1024:.2f} KB")

    # Menyimpan hasil ke CSV
    filename = "hasil_eksperimen.csv"

    fieldnames = [
        "scenario",
        "status",
        "execution_time_ms",
        "nodes_discovered",
        "nodes_expanded",
        "max_stack_size",
        "solution_length",
        "peak_memory_kb"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 65)
    print("Eksperimen selesai.")
    print(f"Hasil disimpan dalam file: {filename}")
    print("=" * 65)


if __name__ == "__main__":
    run_experiment()
