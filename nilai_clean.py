"""Modul penghitung nilai akhir mahasiswa."""

# Konstanta yang menjelaskan bobot penilaian
WEIGHT_UTS = 0.3
WEIGHT_UAS = 0.4
WEIGHT_TUGAS = 0.3

# Konstanta batas huruf mutu
GRADE_THRESHOLDS = {
    'A': 80,
    'B': 70,
    'C': 60,
    'D': 50,
    'E': 0
}


def hitung_nilai_akhir(nilai_uts: float, nilai_uas: float, nilai_tugas: float) -> tuple[float, str]:
    """
    Menghitung nilai akhir dan huruf mutu berdasarkan bobot komponen.

    Args:
        nilai_uts (float): Nilai Ujian Tengah Semester (0-100)
        nilai_uas (float): Nilai Ujian Akhir Semester (0-100)
        nilai_tugas (float): Nilai Tugas (0-100)

    Returns:
        tuple[float, str]: (nilai_akhir, huruf_mutu)
    """
    # Validasi input sederhana
    for nilai in (nilai_uts, nilai_uas, nilai_tugas):
        if not 0 <= nilai <= 100:
            raise ValueError("Semua nilai harus berada dalam rentang 0-100.")

    # Perhitungan nilai akhir
    nilai_akhir = (
        nilai_uts * WEIGHT_UTS +
        nilai_uas * WEIGHT_UAS +
        nilai_tugas * WEIGHT_TUGAS
    )

    # Penentuan huruf mutu (tanpa percabangan berulang)
    huruf_mutu = 'E'
    for huruf, batas in GRADE_THRESHOLDS.items():
        if nilai_akhir >= batas:
            huruf_mutu = huruf
            break

    return nilai_akhir, huruf_mutu


def tampilkan_hasil(nilai_akhir: float, huruf_mutu: str) -> None:
    """Mencetak hasil perhitungan ke layar (tanggung jawab terpisah)."""
    print(f"Nilai Akhir : {nilai_akhir:.2f}")
    print(f"Huruf Mutu  : {huruf_mutu}")


# Contoh penggunaan (bukan bagian dari modul utama)
if __name__ == "__main__":
    try:
        na, hm = hitung_nilai_akhir(85, 78, 90)
        tampilkan_hasil(na, hm)
    except ValueError as e:
        print(f"Error: {e}")
