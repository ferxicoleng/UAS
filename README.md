# 8-Puzzle Solver menggunakan Iterative Depth-First Search (DFS)

## 1. Deskripsi Proyek

Proyek ini merupakan implementasi penyelesaian permainan **8-Puzzle** menggunakan algoritma **Iterative Depth-First Search (DFS)** dengan bahasa pemrograman Python.

8-Puzzle merupakan permainan pada papan berukuran 3 × 3 yang terdiri dari delapan ubin bernomor 1 sampai 8 dan satu kotak kosong yang direpresentasikan dengan angka `0`.

Tujuan permainan adalah mengubah susunan ubin awal (*initial state*) menjadi susunan tujuan (*goal state*) melalui serangkaian perpindahan yang valid.

**Goal State:**

```text
1  2  3
4  5  6
7  8  0
```

Proyek ini berfokus pada:
- Implementasi algoritma Iterative DFS tanpa menggunakan library pencarian siap pakai.
- Penggunaan struktur data Stack, Set, dan Dictionary.
- Validasi konfigurasi puzzle dan pemeriksaan solvability.
- Rekonstruksi jalur solusi.
- Pengujian kebenaran algoritma.
- Eksperimen perbandingan performa berdasarkan urutan ekspansi tetangga.

## 2. Teknologi yang Digunakan

| Komponen | Teknologi |
|---|---|
| Bahasa pemrograman | Python 3.13.7 |
| Algoritma pencarian | Iterative Depth-First Search |
| Pengujian | Pytest 9.2.0 |
| Pengukuran waktu | `time.perf_counter()` |
| Pengukuran memori | `tracemalloc` |
| Penyimpanan hasil eksperimen | CSV |

## 3. Struktur File Proyek

```text
8-Puzzle/
│
├── puzzle.py
├── dfs.py
├── main.py
├── experiment.py
│
├── demo_neighbors.py
├── demo_dfs_order.py
│
├── test_solution_path.py
│
├── hasil_perbandingan_urutan.csv
├── hasil_eksperimen.csv
│
└── README.md
```

### Penjelasan File

| File | Fungsi |
|---|---|
| `puzzle.py` | Menyimpan fungsi dasar puzzle, validasi state, menampilkan papan, menghasilkan tetangga, dan memeriksa solvability. |
| `dfs.py` | Mengimplementasikan algoritma Iterative DFS dan rekonstruksi jalur solusi. |
| `main.py` | Menjalankan program utama dan menampilkan proses penyelesaian puzzle. |
| `experiment.py` | Melakukan eksperimen perbandingan Urutan A dan Urutan B. |
| `demo_neighbors.py` | Mendemonstrasikan perpindahan posisi kotak kosong dan state tetangga yang dihasilkan. |
| `demo_dfs_order.py` | Mendemonstrasikan pengaruh urutan ekspansi tetangga terhadap pencarian DFS. |
| `test_solution_path.py` | Menguji validitas jalur solusi dan penanganan konfigurasi yang tidak solvable. |
| `hasil_perbandingan_urutan.csv` | Menyimpan hasil eksperimen perbandingan kedua urutan tetangga. |
| `hasil_eksperimen.csv` | Arsip hasil eksperimen versi sebelumnya. |

## 4. Representasi dan Pemodelan Masalah

Setiap konfigurasi papan direpresentasikan menggunakan tuple yang berisi sembilan elemen.

Contoh:

```python
initial_state = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)
```

Angka `0` menunjukkan posisi kotak kosong.

Tuple digunakan agar setiap konfigurasi state bersifat tetap (*immutable*) dan dapat disimpan sebagai elemen dalam Set maupun sebagai key pada Dictionary.

### Aturan Perpindahan

Kotak kosong hanya dapat berpindah ke empat arah:
- Atas
- Bawah
- Kiri
- Kanan

Perpindahan hanya diperbolehkan apabila posisi tujuan masih berada di dalam batas papan 3 × 3.

## 5. Algoritma yang Digunakan

### Iterative Depth-First Search (DFS)

DFS merupakan algoritma pencarian yang menelusuri satu jalur sedalam mungkin sebelum melakukan backtracking ke jalur lain.

Implementasi proyek ini menggunakan pendekatan iteratif dengan Stack, bukan rekursi.

Urutan proses algoritma:

1. Menerima initial state dan goal state.
2. Mengubah state menjadi tuple dan memvalidasi konfigurasi.
3. Memeriksa apakah puzzle dapat diselesaikan menggunakan inversion count.
4. Membuat Stack dan memasukkan initial state.
5. Membuat Set `visited` untuk mencatat state yang telah ditemukan.
6. Membuat Dictionary `parent` untuk menyimpan hubungan antara state sebelumnya dan state yang ditemukan.
7. Mengambil state teratas menggunakan operasi `pop()`.
8. Memeriksa apakah state tersebut merupakan goal state.
9. Jika belum mencapai tujuan, menghasilkan seluruh state tetangga yang valid.
10. Memasukkan state yang belum pernah ditemukan ke dalam `visited` dan Stack, serta mencatat parent-nya.
11. Mengulangi proses sampai goal state ditemukan atau Stack kosong.

Jika goal state ditemukan, program melakukan rekonstruksi jalur solusi menggunakan Dictionary `parent`.

### Pseudocode

```text
DFS(initial_state, goal_state):

    Validasi initial_state dan goal_state

    Jika puzzle tidak solvable:
        Kembalikan tidak ada solusi

    stack = [initial_state]
    visited = {initial_state}
    parent[initial_state] = None

    Selama stack tidak kosong:

        current = stack.pop()

        Jika current == goal_state:
            Rekonstruksi jalur solusi
            Kembalikan jalur solusi

        neighbors = get_neighbors(current)

        Untuk setiap neighbor:

            Jika neighbor belum ada di visited:

                Tambahkan neighbor ke visited
                parent[neighbor] = current
                Masukkan neighbor ke stack

    Kembalikan tidak ada solusi
```

## 6. Struktur Data yang Digunakan

### A. Stack

Stack digunakan untuk menyimpan state yang akan diproses.

Operasi yang digunakan adalah `append()` untuk memasukkan state dan `pop()` untuk mengambil state terakhir yang dimasukkan.

Stack menerapkan prinsip **LIFO (Last In, First Out)**.

### B. Set (`visited`)

Set digunakan untuk mencatat seluruh state yang sudah ditemukan.

Sebelum memasukkan state tetangga ke Stack, algoritma memeriksa apakah state tersebut sudah ada di dalam `visited`.

Tujuannya adalah mencegah state yang sama dimasukkan berulang kali sehingga menghindari siklus pencarian.

### C. Dictionary (`parent`)

Dictionary digunakan untuk menyimpan hubungan antara state yang ditemukan dengan state sebelumnya.

Contohnya:

```python
parent[neighbor] = current
```

Informasi ini digunakan untuk merekonstruksi jalur dari goal state kembali ke initial state setelah solusi ditemukan.

## 7. Pemeriksaan Solvability

Tidak semua konfigurasi 8-Puzzle dapat mencapai goal state.

Untuk memeriksa apakah suatu konfigurasi dapat diselesaikan, proyek ini menggunakan konsep **Inversion Count**.

Inversion terjadi ketika suatu angka yang lebih besar muncul sebelum angka yang lebih kecil dalam urutan state, dengan mengabaikan angka `0`.

Untuk papan berukuran 3 × 3, konfigurasi awal dapat mencapai konfigurasi tujuan apabila paritas inversion count-nya sama dengan paritas inversion count goal state.

Pemeriksaan ini dilakukan sebelum proses DFS dimulai agar algoritma tidak melakukan pencarian pada konfigurasi yang tidak mungkin mencapai tujuan.

## 8. Kompleksitas Algoritma

Misalkan:
- \(V\) = jumlah state yang ditemukan.
- \(E\) = jumlah hubungan atau perpindahan antar-state.
- \(L\) = panjang jalur solusi.

### Kompleksitas Waktu

DFS pada graph memiliki kompleksitas waktu:

\[
O(V+E)
\]

Pada 8-Puzzle, setiap state memiliki paling banyak empat tetangga. Oleh karena itu, jumlah edge sebanding dengan jumlah vertex:

\[
E=O(V)
\]

Sehingga kompleksitas waktu pencarian dalam kasus terburuk menjadi:

\[
\boxed{O(V)}
\]

### Kompleksitas Ruang

Algoritma menyimpan state yang ditemukan di dalam Stack, Set `visited`, dan Dictionary `parent`.

Dengan demikian, kompleksitas ruangnya adalah:

\[
\boxed{O(V)}
\]

Rekonstruksi jalur solusi membutuhkan waktu tambahan sebesar \(O(L)\).

### Jumlah State 8-Puzzle

Papan 3 × 3 memiliki sembilan posisi sehingga jumlah seluruh kemungkinan permutasi adalah:

\[
9! = 362.880
\]

Namun, hanya setengah dari konfigurasi tersebut yang dapat mencapai suatu goal state tertentu.

\[
\frac{9!}{2}=181.440
\]

Jadi, terdapat maksimal **181.440 konfigurasi yang solvable** untuk satu goal state pada 8-Puzzle standar.

**Catatan:** DFS tidak menjamin menemukan jalur terpendek. Jalur yang ditemukan bergantung pada urutan ekspansi tetangga.

## 9. Pengujian Program

Pengujian dilakukan menggunakan Pytest melalui file `test_solution_path.py`.

Pengujian mencakup:

- Goal State.
- Puzzle dengan satu langkah penyelesaian.
- Puzzle dengan dua langkah penyelesaian.
- Konfigurasi menantang.
- Penggunaan dua urutan ekspansi tetangga.
- Validasi jalur solusi.
- Penanganan jalur yang tidak valid.
- Penanganan konfigurasi yang tidak solvable.

Hasil pengujian terakhir:

```text
============================= test session starts =============================
collected 15 items

============================== 15 passed =====================================
```

**Hasil: 15 pengujian berhasil, tanpa kegagalan.**

## 10. Eksperimen Perbandingan Urutan Tetangga

Eksperimen dilakukan untuk mengetahui pengaruh urutan ekspansi tetangga terhadap performa algoritma DFS.

Dua urutan diuji:

### Urutan A

```python
ORDER_A = [
    (-1, 0),  # Atas
    (1, 0),   # Bawah
    (0, -1),  # Kiri
    (0, 1)    # Kanan
]
```

### Urutan B

```python
ORDER_B = [
    (0, 1),   # Kanan
    (0, -1),  # Kiri
    (1, 0),   # Bawah
    (-1, 0)   # Atas
]
```

Kedua urutan diuji menggunakan empat skenario:
1. Goal State.
2. Satu Langkah.
3. Dua Langkah.
4. Konfigurasi Menantang.

### Metode Pengukuran

Pengukuran dilakukan menggunakan beberapa pendekatan:

- **Warm-up:** menjalankan DFS sebelum pengukuran untuk mengurangi pengaruh eksekusi awal.
- **Batch calibration:** menentukan jumlah pemanggilan DFS dalam satu batch hingga durasi pengukuran mencapai minimal 0,05 detik.
- **Execution time:** setiap urutan diuji sebanyak 10 pengulangan. Waktu satu eksekusi diperoleh dari total waktu batch dibagi jumlah pemanggilan DFS.
- **Memory usage:** menggunakan `tracemalloc` sebanyak 3 pengulangan dan mengambil median peak memory.
- **Alternating order:** urutan pengujian A dan B dijalankan secara bergantian untuk mengurangi pengaruh urutan pengujian.

### Hasil Eksperimen

Berikut median waktu eksekusi yang diperoleh:

| Skenario | Urutan A (ms) | Urutan B (ms) |
|---|---:|---:|
| Goal State | 0,0056 | 0,0057 |
| Satu Langkah | 0,0077 | 397,0018 |
| Dua Langkah | 305,3587 | 0,6212 |
| Konfigurasi Menantang | 117,3266 | 294,6147 |

### Analisis Hasil

**1. Goal State**

Kedua urutan memiliki waktu eksekusi yang hampir sama karena initial state sudah merupakan goal state. Algoritma hanya perlu memproses satu state.

**2. Satu Langkah**

Urutan A menemukan solusi dengan cepat. Sebaliknya, Urutan B menjelajahi seluruh 181.440 state yang solvable sebelum menemukan solusi.

Hal ini menunjukkan bahwa urutan ekspansi tetangga dapat memengaruhi seberapa cepat DFS menemukan tujuan.

**3. Dua Langkah**

Urutan B jauh lebih cepat dibandingkan Urutan A. Urutan B menemukan 588 state dan memproses 329 state, sedangkan Urutan A menemukan 170.323 state dan memproses 135.586 state.

**4. Konfigurasi Menantang**

Urutan A memiliki waktu eksekusi lebih rendah dibandingkan Urutan B. Perbedaan ini menunjukkan bahwa urutan ekspansi yang menguntungkan pada satu konfigurasi belum tentu menguntungkan pada konfigurasi lainnya.

### Kesimpulan Eksperimen

Berdasarkan hasil pengujian, tidak terdapat satu urutan ekspansi tetangga yang selalu menghasilkan performa terbaik untuk semua konfigurasi.

Performa DFS dipengaruhi oleh hubungan antara konfigurasi awal, urutan ekspansi tetangga, dan jalur pencarian yang dijelajahi.

Dengan demikian, pemilihan urutan tetangga merupakan salah satu faktor yang dapat memengaruhi efisiensi pencarian DFS.

**Catatan:** hasil waktu dan memori merupakan hasil pengukuran pada lingkungan pengujian proyek ini. Nilainya dapat berbeda pada perangkat lain. Pengukuran memori menggunakan `tracemalloc` hanya mencakup alokasi memori Python yang dilacak.

## 11. Cara Menjalankan Program

Pastikan Python sudah terpasang.

### Menjalankan Program Utama

```powershell
py main.py
```

### Menjalankan Demo Tetangga

```powershell
py demo_neighbors.py
```

### Menjalankan Demo Urutan DFS

```powershell
py demo_dfs_order.py
```

### Menjalankan Eksperimen

```powershell
py experiment.py
```

Hasil eksperimen akan disimpan ke:

```text
hasil_perbandingan_urutan.csv
```

### Menjalankan Pengujian

Install Pytest jika belum tersedia:

```powershell
py -m pip install pytest
```

Kemudian jalankan:

```powershell
py -m pytest -v
```

## 12. Kesimpulan Proyek

Proyek ini berhasil mengimplementasikan algoritma Iterative Depth-First Search untuk menyelesaikan permasalahan 8-Puzzle menggunakan struktur data Stack, Set, dan Dictionary.

Implementasi telah dilengkapi dengan validasi konfigurasi, pemeriksaan solvability, rekonstruksi jalur solusi, serta pengujian menggunakan Pytest.

Eksperimen menunjukkan bahwa urutan ekspansi tetangga berpengaruh terhadap jumlah state yang dijelajahi dan waktu yang dibutuhkan DFS untuk menemukan solusi.

Meskipun DFS dapat menyelesaikan puzzle, algoritma ini tidak menjamin jalur terpendek. Hasil pencarian sangat bergantung pada urutan ekspansi dan konfigurasi awal yang diberikan.