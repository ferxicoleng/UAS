
import csv
import time
import tracemalloc
import statistics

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


# Urutan A: Atas, Bawah, Kiri, Kanan
ORDER_A = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# Urutan B: Kanan, Kiri, Bawah, Atas
ORDER_B = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0)
]


NEIGHBOR_ORDERS = [
    ("Urutan A", ORDER_A),
    ("Urutan B", ORDER_B)
]


# Jumlah pengulangan pengukuran waktu
REPETITIONS = 10


def run_single_experiment(case, order_name, directions):

    initial_state = case["initial_state"]

    # Warm-up: menjalankan sekali sebelum pengukuran
    dfs(initial_state, directions=directions)

    execution_times = []

    # Pengukuran waktu
    for _ in range(REPETITIONS):

        start_time = time.perf_counter()

        path, discovered, expanded, max_stack = dfs(
            initial_state,
            directions=directions
        )

        end_time = time.perf_counter()

        execution_times.append(end_time - start_time)

    average_time = statistics.mean(execution_times)
    median_time = statistics.median(execution_times)

    # Pengukuran memori secara terpisah
    tracemalloc.start()

    dfs(initial_state, directions=directions)

    current_memory, peak_memory = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    # Menghitung panjang solusi
    if path is not None:
        solution_length = len(path) - 1
        status = "Berhasil"
    else:
        solution_length = None
        status = "Tidak ditemukan"

    return {
        "scenario": case["name"],
        "neighbor_order": order_name,
        "status": status,
        "execution_time_avg_ms": average_time * 1000,
        "execution_time_median_ms": median_time * 1000,
        "nodes_discovered": discovered,
        "nodes_expanded": expanded,
        "max_stack_size": max_stack,
        "solution_length": solution_length,
        "peak_memory_kb": peak_memory / 1024
    }


def run_experiment():

    results = []

    print("=" * 75)
    print("PERBANDINGAN PERFORMA 8-PUZZLE - ITERATIVE DFS")
    print("=" * 75)

    for case in TEST_CASES:

        print(f"\nSKENARIO: {case['name']}")

        for order_name, directions in NEIGHBOR_ORDERS:

            result = run_single_experiment(
                case,
                order_name,
                directions
            )

            results.append(result)

            print(f"\n  {order_name}")
            print("  Status              :", result["status"])
            print(
                "  Rata-rata waktu     :",
                f"{result['execution_time_avg_ms']:.4f} ms"
            )
            print(
                "  Median waktu        :",
                f"{result['execution_time_median_ms']:.4f} ms"
            )
            print("  State ditemukan     :", result["nodes_discovered"])
            print("  State diproses      :", result["nodes_expanded"])
            print("  Maksimum Stack      :", result["max_stack_size"])
            print("  Panjang solusi      :", result["solution_length"])
            print(
                "  Peak memory         :",
                f"{result['peak_memory_kb']:.2f} KB"
            )

    # Menyimpan hasil ke CSV
    filename = "hasil_perbandingan_urutan.csv"

    fieldnames = [
        "scenario",
        "neighbor_order",
        "status",
        "execution_time_avg_ms",
        "execution_time_median_ms",
        "nodes_discovered",
        "nodes_expanded",
        "max_stack_size",
        "solution_length",
        "peak_memory_kb"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 75)
    print("Eksperimen selesai.")
    print(f"Hasil disimpan dalam: {filename}")
    print("=" * 75)


if __name__ == "__main__":
    run_experiment()
