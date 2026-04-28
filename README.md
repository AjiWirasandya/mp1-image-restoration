# Mini Project 1 — Image Restoration

**Nama:** Aji Wirasandya Pratama  
**NRP:** 5024221044  
**Mata Kuliah:** Pengolahan Citra dan Video  

## Deskripsi Tugas
Repositori ini berisi implementasi program untuk merestorasi citra `lena_noisy.png` yang mengalami beberapa jenis degradasi, yaitu *low contrast*, *Gaussian noise*, *salt-and-pepper noise*, dan *blur*. Seluruh tahapan pemrosesan citra, termasuk operasi spasial dan transformasi intensitas, diimplementasikan secara manual menggunakan pustaka `NumPy` tanpa menggunakan fungsi pemrosesan bawaan dari OpenCV.

## Pipeline Restorasi
Pemrosesan dilakukan pada masing-masing *channel* warna (Merah, Hijau, Biru) secara berurutan dengan alur sebagai berikut:

1. **Median Filter (2 Iterasi: 7x7 dan 5x5)**
   - **Tujuan:** Menghilangkan *salt-and-pepper noise*.
   - **Alasan:** Median filter merupakan filter non-linear yang sangat efektif untuk mereduksi *impulse noise* (titik hitam/putih ekstrem) dengan cara mengambil nilai tengah dari ketetanggaan piksel. Penggunaan dua iterasi dengan ukuran kernel yang mengecil bertujuan untuk membersihkan *noise* secara maksimal namun tetap menjaga ketajaman tepi (*edges*) citra.

2. **Gaussian Filter (Kernel 5x5, Sigma 1.5)**
   - **Tujuan:** Mereduksi sisa *Gaussian noise*.
   - **Alasan:** Operasi konvolusi menggunakan kernel distribusi Gaussian berfungsi untuk menghaluskan (*smoothing*) variasi intensitas piksel acak yang tersisa dari tahap sebelumnya.

3. **Percentile Histogram Stretching (Batas 2% - 98%)**
   - **Tujuan:** Memperbaiki masalah *low contrast*.
   - **Alasan:** Transformasi ini meregangkan rentang intensitas warna piksel agar memenuhi skala 0-255. Penggunaan persentil (mengabaikan 2% piksel tergelap dan 2% piksel diterang) dipilih untuk menghindari pengaruh nilai piksel *outlier* yang dapat menyebabkan pergeseran warna yang tidak wajar.

4. **Unsharp Masking**
   - **Tujuan:** Memperbaiki efek *blur* dan mempertegas detail.
   - **Alasan:** Teknik ini mengekstraksi komponen frekuensi tinggi (detail/tepi) dari citra dengan cara mengurangkan citra asli dengan versi *blurred*-nya, kemudian menambahkannya kembali ke citra untuk meningkatkan ketajaman visual.

## Perbandingan Visual

| Citra Input (Rusak) | Citra Hasil Restorasi |
|:---:|:---:|
| ![Noisy](input/lena_noisy.png) | ![Restored](output/lena_restored_final_v2.png) |

## Analisis
- **Keberhasilan:** Pipeline yang diusulkan mampu mengatasi komplikasi dari empat jenis degradasi sekaligus. *Salt-and-pepper noise* terhapus dengan baik tanpa menghilangkan struktur wajah objek, dan rentang kontras berhasil dipulihkan sehingga warna citra tampak natural.
- **Ruang Peningkatan:** Terdapat *trade-off* (kompromi) konstan antara penghalusan *noise* dan pelestarian detail. Penggunaan *Unsharp Masking* di akhir tahap cukup membantu, namun pendekatan yang lebih adaptif (seperti *Bilateral Filter*) mungkin dapat mempertahankan batas objek dengan lebih baik saat menghaluskan *Gaussian noise*.

## Cara Menjalankan Program

1. Pastikan lingkungan Python sudah terpasang.
2. Instal dependensi yang dibutuhkan:
   ```bash
   pip install numpy opencv-python matplotlib