# Eksplorasi Data dan Klasifikasi Dataset Penyakit
**Course 1 – Exploratory Data Analysis for Machine Learning**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B1%5D/Analisis_Zaki_Dataset_Penyakit.ipynb)

Analisis eksploratif menyeluruh atas dataset pasien (Normal, Diabetes, Hipertensi, Jantung): audit kualitas data, EDA, rekayasa fitur, pengujian hipotesis berkoreksi Holm, dan model klasifikasi baseline yang disajikan lewat **aplikasi web Gradio**.

## Data
`dataset_penyakit.csv`: 101 baris, 9 kolom, tanpa nilai hilang, duplikat, atau pencilan IQR.

| Kolom | Peran |
|---|---|
| `Umur`, `Tekanan_Darah`, `Kadar_Gula`, `Detak_Jantung`, `BMI` | fitur numerik |
| `Jenis_Kelamin`, `Riwayat_Keluarga`, `Gaya_Hidup` | fitur kategorikal |
| `Penyakit` | target 4 kelas (Normal 30, Diabetes 24, Hipertensi 24, Jantung 23) |

Data terlalu rapi secara statistik (korelasi antar fitur hingga sekitar 0,99, tanpa pencilan), sehingga **kemungkinan sintetis**. Hasil di bawah menggambarkan masalah yang mudah, bukan kinerja klinis.

## Metode
1. **Audit kualitas:** nilai hilang, duplikat, spasi berlebih, pencilan (IQR dan z-skor dalam kelas).
2. **EDA:** distribusi, perbandingan antar kelas, asosiasi kategorikal, korelasi Pearson dan VIF.
3. **Rekayasa fitur:** encoding biner dan ordinal, kelompok umur, kategori BMI, tekanan darah, dan gula, serta komponen PCA pertama (menangkap 99,2% varians fitur fisiologis). Simulasi imputasi (5% sel disembunyikan): KNN (RMSE 0,486) lebih baik daripada median (0,867).
4. **Uji hipotesis** H1 sampai H5 dengan koreksi Holm.
5. **Pemodelan:** Regresi Logistik, Random Forest, dan Gradient Boosting dengan *repeated stratified 5-fold CV* (5 kali), plus **kontrol negatif** (hanya `Jenis_Kelamin`) untuk memeriksa kebocoran.

## Temuan EDA
- Umur, tekanan darah, detak jantung, dan BMI naik berurutan: Normal < Diabetes < Hipertensi < Jantung.
- `Kadar_Gula` satu-satunya fitur non-monoton (tertinggi pada Diabetes) dan independen dari blok lainnya (VIF sekitar 2). Empat fitur lain sangat kolinear (VIF 71 sampai 140).
- `Gaya_Hidup` dan `Riwayat_Keluarga` hampir menentukan Normal vs Sakit. `Jenis_Kelamin` tidak informatif.

## Hasil uji hipotesis
| Hipotesis | Uji | Hasil | Keputusan (Holm) |
|---|---|---|---|
| H1 Tekanan darah beda antar kelompok | ANOVA, Kruskal-Wallis | F = 502,9; eta² = 0,94 | Tolak H0 |
| H2 Gula Diabetes vs non-Diabetes | Welch t, Mann-Whitney, permutasi, bootstrap | 154,2 vs 112,4 (selisih 41,9; CI 95% 35,9 sampai 47,8); Hedges g = 2,21 | Tolak H0 |
| H3 Gaya hidup vs penyakit | χ², V Cramér, permutasi | V = 0,73 | Tolak H0 |
| H4 Riwayat keluarga vs sakit | Fisher exact | p = 1,2e-23 | Tolak H0 |
| H5 Jenis kelamin vs penyakit (kontrol negatif) | χ² | p = 0,947 | Gagal tolak H0 |

## Hasil model (CV berulang, baseline kelas mayoritas = 0,297)
| Skenario | Model | Akurasi | F1-macro |
|---|---|---|---|
| Semua fitur | **Regresi Logistik** | **0,980** | **0,980** |
| Semua fitur | Random Forest | 0,980 | 0,979 |
| Semua fitur | Gradient Boosting | 0,958 | 0,957 |
| Tanpa Riwayat dan Gaya Hidup | Regresi Logistik | 0,990 | 0,989 |
| Kontrol negatif (hanya Jenis_Kelamin) | Regresi Logistik | 0,252 | 0,107 |

**Model akhir: Regresi Logistik** (paling sederhana di antara yang setara) dan dilatih ulang pada seluruh data. Dua pasien batas salah diklasifikasi pada validasi silang. Kontrol negatif berada di sekitar tebakan acak, sehingga tidak ada indikasi kebocoran lewat `Jenis_Kelamin`.

## Demo web (Gradio)
Sel terakhir notebook menjalankan tiga tab: **Prediksi** (slider dan pilihan, probabilitas per kelas, peringatan bila input di luar rentang data latih atau keyakinan rendah), **Eksplorasi data**, dan **Tentang model**.

**Prediksi** (contoh pasien dari data):

![Prediksi](assets/gradio_prediksi.png)

**Eksplorasi data:**

![Eksplorasi data](assets/gradio_eksplorasi.png)

## Menjalankan
Di komputer sendiri: `pip install -r requirements.txt`, lalu `jupyter notebook Analisis_Zaki_Dataset_Penyakit.ipynb`. Di Google Colab cukup klik badge di atas; jika `dataset_penyakit.csv` belum ada, sel pertama mengunduhnya dari repo ini. Untuk memakai alur lama berbasis Google Drive, ubah `GUNAKAN_DRIVE = True` di sel pertama.

## Keterbatasan
Data sangat kecil dan tampak sintetis; setiap pasien hanya punya satu label padahal komorbiditas umum; model tidak boleh dipakai di luar rentang data latih; gaya hidup dan riwayat keluarga berisiko menjadi kebocoran label bila dicatat setelah diagnosis. **Bukan alat diagnosis dan bukan saran medis.**

## Langkah lanjut
Data nyata yang lebih besar dengan validasi eksternal, model multi-label untuk komorbid, audit fairness, dan klarifikasi satuan pengukuran.

## Struktur
```
Analisis_Zaki_Dataset_Penyakit.ipynb   analisis lengkap + demo Gradio
dataset_penyakit.csv                    data mentah
dataset_penyakit_bersih.csv             data setelah pembersihan dan rekayasa fitur
model_penyakit.joblib                   model final (Regresi Logistik)
meta_model.json                         metadata model (kelas, fitur, rentang, skor CV)
assets/                                 tangkapan layar aplikasi
requirements.txt
```
