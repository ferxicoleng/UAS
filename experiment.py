
import csv
import time
import tracemalloc
import statistics

from dfs import dfs
from puzzle import GOAL_STATE


# ==================================================
# 1. KONFIGURASI PENGUJIAN
# ==================================================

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


ORDER_A = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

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


REPETITIONS = 10
MEMORY_REPETITIONS = 3
TARGET_BATCH_SECONDS = 0.05


# ==================================================
# 2. MENENTUKAN UKURAN BATCH
# ==================================================

def calibrate_batch_size(initial_state, directions):
    batch_size = 1

    while True:
        start_time = time.perf_counter()

        for _ in range(batch_size):
            dfs(initial_state, directions=directions)

        elapsed_time = time.perf_counter() - start_time

        if elapsed_time >= TARGET_BATCH_SECONDS:
            return batch_size

        batch_size *= 2


# ==================================================
# 3. MENGUKUR WAKTU EKSEKUSI
# ==================================================

def measure_execution_time(initial_state, directions, batch_size):
    start_time = time.perf_counter()

    for _ in range(batch_size):
        result = dfs(initial_state, directions=directions)

    end_time = time.perf_counter()

    elapsed_time = end_time - start_time

    # Waktu rata-rata satu kali eksekusi DFS
    average_time = elapsed_time / batch_size

    return average_time, result


# ==================================================
# 4. MENGUKUR PENGGUNAAN MEMORI
# ==================================================

def measure_memory(initial_state, directions):
    memory_results = []

    for _ in range(MEMORY_REPETITIONS):
        tracemalloc.start()

        try:
            dfs(initial_state, directions=directions)

            current_memory, peak_memory = (
                tracemalloc.get_traced_memory()
            )

            memory_results.append(peak_memory)

        finally:
            tracemalloc.stop()

    return statistics.median(memory_results) / 1024


# ==================================================
# 5. MENYIAPKAN SATU EKSPERIMEN
# ==================================================

def prepare_experiment(initial_state, directions):

    # Warm-up
    dfs(initial_state, directions=directions)

    # Menentukan jumlah DFS dalam satu batch
    batch_size = calibrate_batch_size(
        initial_state,
        directions
    )

    return batch_size


# ==================================================
# 6. MENJALANKAN EKSPERIMEN
# ==================================================

def run_experiment():

    results = []

    print("=" * 75)
    print("PERBANDINGAN PERFORMA 8-PUZZLE - ITERATIVE DFS")
    print("=" * 75)

    for case in TEST_CASES:

        initial_state = case["initial_state"]

        print(f"\nSKENARIO: {case['name']}")

        # Menyiapkan masing-masing urutan
        batch_sizes = {}

        for order_name, directions in NEIGHBOR_ORDERS:
            batch_sizes[order_name] = prepare_experiment(
                initial_state,
                directions
            )

        # Menampung hasil waktu setiap urutan
        timing_results = {
            "Urutan A": [],
            "Urutan B": []
        }

        last_results = {}

        # Pengukuran waktu secara bergantian
        for repetition in range(REPETITIONS):

            if repetition % 2 == 0:
                current_orders = NEIGHBOR_ORDERS
            else:
                current_orders = list(reversed(NEIGHBOR_ORDERS))

            for order_name, directions in current_orders:

                elapsed, result = measure_execution_time(
                    initial_state,
                    directions,
                    batch_sizes[order_name]
                )

                timing_results[order_name].append(elapsed)
                last_results[order_name] = result

        # Mengolah hasil setiap urutan
        for order_name, directions in NEIGHBOR_ORDERS:

            execution_times = timing_results[order_name]

            average_time = statistics.mean(execution_times)
            median_time = statistics.median(execution_times)

            path, discovered, expanded, max_stack = (
                last_results[order_name]
            )

            # Pengukuran memori dilakukan terpisah
            peak_memory = measure_memory(
                initial_state,
                directions
            )

            if path is not None:
                solution_length = len(path) - 1
                status = "Berhasil"
            else:
                solution_length = None
                status = "Tidak ditemukan"

            result_data = {
                "scenario": case["name"],
                "neighbor_order": order_name,
                "status": status,
                "execution_time_avg_ms": average_time * 1000,
                "execution_time_median_ms": median_time * 1000,
                "nodes_discovered": discovered,
                "nodes_expanded": expanded,
                "max_stack_size": max_stack,
                "solution_length": solution_length,
                "peak_memory_kb": peak_memory,
                "batch_size": batch_sizes[order_name],
                "repetitions": REPETITIONS
            }

            results.append(result_data)

            print(f"\n  {order_name}")
            print("  Status              :", status)
            print(
                "  Rata-rata waktu     :",
                f"{average_time * 1000:.4f} ms"
            )
            print(
                "  Median waktu        :",
                f"{median_time * 1000:.4f} ms"
            )
            print("  Jumlah pengulangan  :", REPETITIONS)
            print("  DFS per batch       :", batch_sizes[order_name])
            print("  State ditemukan     :", discovered)
            print("  State diproses      :", expanded)
            print("  Maksimum Stack      :", max_stack)
            print("  Panjang solusi      :", solution_length)
            print(
                "  Peak memory         :",
                f"{peak_memory:.2f} KB"
            )

    # ==================================================
    # 7. MENYIMPAN HASIL KE CSV
    # ==================================================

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
        "peak_memory_kb",
        "batch_size",
        "repetitions"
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
