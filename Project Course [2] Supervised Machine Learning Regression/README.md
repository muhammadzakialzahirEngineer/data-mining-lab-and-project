# Prediksi Harga Berlian dengan Regresi Linier
**Course 2 – Supervised Machine Learning: Regression**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B2%5D/diamond_price_regression.ipynb)

Analisis dan pemodelan harga berlian berdasarkan berat, kualitas potongan, warna, kejernihan, dan proporsinya.

## Tujuan
- **Prediksi:** memperkirakan harga berlian dengan galat serendah mungkin pada data baru.
- **Penjelasan:** mengukur pengaruh tiap karakteristik terhadap harga.
- **Perbandingan:** memilih variasi regresi linier terbaik dengan *cross-validation*.

## Data
[Diamonds](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv) dari repositori `seaborn-data`: 53.940 baris dan 10 kolom. Data dibaca langsung dari URL, jadi tidak perlu diunduh manual (koneksi internet diperlukan).

| Variabel | Keterangan |
|---|---|
| `price` | Harga dalam USD (target) |
| `carat` | Berat berlian |
| `cut` | Kualitas potongan (Fair sampai Ideal) |
| `color` | Warna (J sampai D) |
| `clarity` | Kejernihan (I1 sampai IF) |
| `depth`, `table` | Proporsi geometri (%) |
| `x`, `y`, `z` | Dimensi (mm) |

## Metode
1. **Pembersihan data:** membuang duplikat dan nilai yang tidak wajar (174 baris, 0,32%), menyisakan 53.766 baris.
2. **Eksplorasi:** `price` sangat miring ke kanan (skewness sekitar 1,6) dan hubungan `carat` dengan harga hampir linier pada skala log-log.
3. **Seleksi fitur:** `x`, `y`, `z` dikeluarkan karena multikolinearitas dengan `carat` (korelasi sekitar 0,98).
4. **Pemodelan:** encoding ordinal, pembagian data 80/20, dan 5-fold cross-validation.

## Hasil
| Model | CV R² | Test R² | MAE (USD) | RMSE (USD) |
|---|---|---|---|---|
| A. Regresi linier (baseline) | 0,9045 | 0,9032 | 848 | 1.222 |
| B. log(price) | -252,80 | -19,02 | 1.828 | 17.576 |
| C. log(price) + log(carat) | 0,9422 | 0,9424 | 458 | 943 |
| **D. C + polinomial derajat 2 + Ridge** | **0,9570** | **0,9563** | **383** | **821** |
| E. C + polinomial derajat 2 + Lasso | 0,9563 | 0,9564 | 385 | 820 |

**Model D** dipilih karena CV R²-nya tertinggi. Median galat persentasenya 8,3%, 58,3% prediksi berada dalam ±10% dan 88,2% dalam ±20% dari harga asli. Model B gagal karena hanya target yang ditransformasi, sehingga galat membesar secara eksponensial pada berlian besar.

## Temuan utama
Berdasarkan koefisien model C (lebih mudah ditafsirkan), dengan faktor lain dijaga tetap:

| Perubahan | Perkiraan efek pada harga |
|---|---|
| Berat naik 10% | +19,6% |
| Kejernihan naik 1 tingkat | +13,0% |
| Warna naik 1 tingkat | +8,1% |
| Potongan naik 1 tingkat | +3,0% |

`depth` dan `table` hampir tidak berpengaruh. Secara praktis: nilai berlian mulai dari berat, lalu kejernihan dan warna; potongan dan proporsi adalah faktor sekunder pada data ini.

## Menjalankan
Di komputer sendiri: `pip install -r requirements.txt`, lalu `jupyter notebook diamond_price_regression.ipynb`. Di Google Colab cukup klik badge di atas.

## Keterbatasan
- Galat persentase lebih besar pada berlian murah (median 11,4% di bawah USD 1.000, 7,2% sampai 7,6% pada segmen lain), sedangkan galat dalam dolar paling besar pada berlian mahal.
- Data bersifat historis, sehingga tidak mencerminkan harga pasar saat ini.
- Tidak ada informasi sertifikasi, fluoresensi, atau merek.
- Transformasi balik `exp()` belum memakai koreksi *smearing*.
- Koefisien menunjukkan asosiasi, bukan sebab-akibat.

## Langkah lanjut
Mencoba one-hot encoding dan interaksi fitur, menambahkan interval prediksi, dan membandingkan dengan *gradient boosting*.

## Struktur
```
diamond_price_regression.ipynb   analisis lengkap
requirements.txt
```
