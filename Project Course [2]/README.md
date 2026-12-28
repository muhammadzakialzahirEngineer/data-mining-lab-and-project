# 💎 Prediksi Harga Berlian dengan Regresi Linier

Analisis dan pemodelan harga berlian berdasarkan berat, kualitas potongan, warna, kejernihan, dan proporsinya.

## 🎯 Tujuan

- **Prediksi:** memperkirakan harga berlian dengan galat serendah mungkin pada data baru.
- **Penjelasan:** mengukur pengaruh tiap karakteristik terhadap harga.
- **Perbandingan:** memilih variasi regresi linier terbaik dengan *cross-validation*.

## 📊 Dataset

[Diamonds](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/diamonds.csv) dari repositori `seaborn-data`, berisi 53.940 baris dan 10 kolom. Data dibaca langsung dari URL, sehingga tidak perlu diunduh manual.

| Variabel | Keterangan |
|---|---|
| `price` | Harga dalam USD (target) |
| `carat` | Berat berlian |
| `cut` | Kualitas potongan (Fair sampai Ideal) |
| `color` | Warna (J sampai D) |
| `clarity` | Kejernihan (I1 sampai IF) |
| `depth`, `table` | Proporsi geometri (%) |
| `x`, `y`, `z` | Dimensi (mm) |

## ⚙️ Metodologi

1. **Pembersihan data:** membuang duplikat dan nilai yang tidak wajar (174 baris, 0,32%).
2. **Eksplorasi:** `price` sangat miring ke kanan, dan hubungan `carat` dengan harga hampir linier pada skala log-log.
3. **Seleksi fitur:** `x`, `y`, `z` dikeluarkan karena multikolinearitas dengan `carat`.
4. **Pemodelan:** encoding ordinal, pembagian data 80/20, dan 5-fold cross-validation.

## 📈 Hasil

| Model | CV R² | Test R² | MAE (USD) | RMSE (USD) |
|---|---|---|---|---|
| A. Regresi linier (baseline) | 0,9045 | 0,9032 | 848 | 1.222 |
| B. log(price) | -252,80 | -19,02 | 1.828 | 17.576 |
| C. log(price) + log(carat) | 0,9422 | 0,9424 | 458 | 943 |
| **D. C + polinomial derajat 2 + Ridge** | **0,9570** | **0,9563** | **383** | **821** |
| E. C + polinomial derajat 2 + Lasso | 0,9563 | 0,9564 | 385 | 820 |

**Model D** dipilih karena CV R²-nya tertinggi. Median galat persentasenya 8,3%, dan 88,2% prediksi berada dalam ±20% dari harga asli.

Model B gagal karena hanya target yang ditransformasi, sehingga galat membesar secara eksponensial pada berlian besar.

## 🔍 Temuan Utama

Berdasarkan koefisien model C, dengan faktor lain dijaga tetap:

| Perubahan | Perkiraan efek pada harga |
|---|---|
| Berat naik 10% | +19,6% |
| Kejernihan naik 1 tingkat | +13,0% |
| Warna naik 1 tingkat | +8,1% |
| Potongan naik 1 tingkat | +3,0% |

`depth` dan `table` hampir tidak berpengaruh.

## 🚀 Cara Menjalankan

```bash
git clone https://github.com/USERNAME/diamond-price-prediction.git
cd diamond-price-prediction
pip install numpy pandas matplotlib scipy scikit-learn jupyter
jupyter notebook diamond_price_regression.ipynb
```

Koneksi internet diperlukan untuk memuat dataset.

## ⚠️ Keterbatasan

- Data bersifat historis, sehingga tidak mencerminkan harga pasar saat ini.
- Tidak ada informasi sertifikasi, fluoresensi, atau merek.
- Transformasi balik `exp()` belum memakai koreksi *smearing*.
- Koefisien menunjukkan asosiasi, bukan sebab-akibat.

## 🔮 Pengembangan Selanjutnya

- Mencoba one-hot encoding dan interaksi fitur.
- Menambahkan interval prediksi.
- Membandingkan dengan *gradient boosting*.

## 🛠️ Teknologi

Python, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Jupyter Notebook
