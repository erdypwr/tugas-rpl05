# Code Audit Minggu 5 - Student Grade Calculator

Aplikasi ini menghitung nilai akhir mahasiswa berdasarkan UTS, UAS, dan Tugas.

## 🧾 Hasil Code Audit

| No | Pelanggaran                            | Prinsip Dilanggar                       |
|----|----------------------------------------|-----------------------------------------|
| 1  | Nama fungsi `n` tidak deskriptif       | Meaningful Names                        |
| 2  | Nama parameter `a, b, c` tidak jelas   | Meaningful Names                        |
| 3  | *Magic numbers* 0.3, 0.4, 80, 70, ...  | No Magic Numbers / Constants            |
| 4  | Fungsi melakukan **dua hal**: hitung + tampilkan (print) | Single Responsibility Principle |
| 5  | Tidak ada dokumentasi atau docstring   | Meaningful Comments                     |
| 6  | Duplikasi batas nilai bisa disederhanakan dengan struktur data | DRY (Don't Repeat Yourself)   |
| 7  | Tidak ada validasi input (misal nilai > 100) | Error Handling                     |

## ✅ Perbandingan Sebelum vs Sesudah

| Aspek               | Kode Asli                     | Kode Perbaikan                         |
|---------------------|-------------------------------|----------------------------------------|
| Nama fungsi         | `n()`                         | `hitung_nilai_akhir()`                 |
| Nama parameter      | `a, b, c`                     | `nilai_uts, nilai_uas, nilai_tugas`    |
| Konstanta           | Angka 0.3, 0.4, 80, 70... langsung di kode | `WEIGHT_UTS`, `GRADE_THRESHOLDS` |
| Tanggung jawab      | Hitung + print dalam satu fungsi | Fungsi terpisah: hitung & tampilkan |
| Dokumentasi         | Tidak ada                     | Docstring lengkap + type hints         |
| Penanganan error    | Tidak ada                     | Validasi rentang nilai 0-100           |
| Penentuan huruf     | Rantai `if-elif` panjang      | Loop pada dictionary batas nilai       |
