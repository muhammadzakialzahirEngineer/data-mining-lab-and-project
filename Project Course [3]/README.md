# Klasifikasi Status Kesehatan Server Cloud
**Course 3 – Supervised Machine Learning: Classification**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B3%5D/server_status_classification.ipynb)

Memprediksi `Status` operasional server (**Idle, Running, Degraded, Critical**) dari telemetri server cloud agar tim operasi bisa melakukan pemeliharaan proaktif. Tiga keluarga algoritme dibandingkan: **KNN, SVM, dan Decision Tree**. Model akhir disajikan sebagai **aplikasi web Gradio**.

## Data
`data/cloud_maintenance_dataset.csv`: 600 baris, 9 kolom (pemisah `;`), lima lokasi (Jakarta, Surabaya, Bandung, Medan, Singapore). Tidak ada nilai hilang atau duplikat. Data tampak bersih dan kemungkinan sintetis.

| Kolom | Peran |
|---|---|
| `CPU`, `Memory`, `Disk`, `Network`, `Error` | fitur numerik |
| `Server_Type`, `Location` | fitur kategorikal (one-hot) |
| `Status` | target (Running 231, Degraded 149, Idle 133, Critical 87) |
| `Priority` | **dikeluarkan**: hampir sepenuhnya ditentukan oleh `Status` (kebocoran data) |

Fitur rekayasa: `Resource_Avg`, `Resource_Max`, dan `Error_Rate_Flag` (Error >= 30).

## Metode
Pembagian stratified 80/20 (`random_state=42`), seluruh praproses di dalam `Pipeline`, metrik utama **F1-macro** pada validasi silang 5-fold. Sembilan konfigurasi model dibandingkan, lalu tiap algoritme disetel dengan `GridSearchCV`.

## Hasil (data uji, 120 baris)
| Model | CV F1 | Akurasi uji | F1-macro uji |
|---|---|---|---|
| KNN (k=15, distance) | 0,925 | 92,5% | 0,909 |
| SVM RBF (C=1) | 0,959 | 96,7% | 0,957 |
| **Decision Tree (entropy, depth=4, leaf=3)** | **0,960** | **96,7%** | **0,957** |

**Model akhir: Decision Tree.** Kinerjanya setara SVM, tetapi aturannya transparan dan dapat dijadikan ambang peringatan operasional.

## Temuan utama
- Status ditentukan oleh `Resource_Avg` (importance pohon 71%), `Resource_Max` (20%), dan `Error` (8%). Jenis server dan lokasi tidak berpengaruh.
- Kesalahan terbanyak ada di batas kelas bersebelahan. Recall kelas **Critical** hanya 82,4% (14 dari 17), jadi model sebaiknya menjadi alat bantu keputusan, bukan keputusan otomatis.

## Menjalankan
Di komputer sendiri: `pip install -r requirements.txt`, lalu `jupyter notebook server_status_classification.ipynb`. Di Google Colab cukup klik badge di atas; jika `data/` belum ada, sel pertama mengunduh dataset dari repo GitHub ini secara otomatis.

## Demo web (Gradio)
Sel terakhir notebook menjalankan dua tab: **prediksi tunggal** (slider metrik + dropdown, hasil berupa probabilitas dan rekomendasi tindakan) dan **prediksi massal** (unggah CSV dengan kolom `CPU, Memory, Disk, Network, Error, Server_Type, Location`).

## Keterbatasan
Data kecil (satu kesalahan prediksi = 0,8 poin persentase), kemungkinan sintetis, satu snapshot tanpa dimensi waktu, dan belum divalidasi pada lokasi atau periode lain.

## Langkah lanjut
Data produksi nyata dan fitur deret waktu, penanganan recall *Critical* (`class_weight`, SMOTE, ambang keputusan), model ensemble (Random Forest, Gradient Boosting), repeated CV dan validasi eksternal, serta pemantauan drift.

## Tampilan aplikasi (setelah dijalankan)
Tangkapan layar berikut diambil dari aplikasi Gradio yang benar-benar berjalan dari notebook ini.

**Prediksi tunggal** (contoh server dengan beban sangat tinggi):

![Prediksi tunggal](assets/gradio_prediksi_tunggal.png)

**Prediksi massal** (unggah CSV, tiap baris diberi `Predicted_Status` dan `Confidence`):

![Prediksi massal](assets/gradio_prediksi_csv.png)

## Struktur
```
server_status_classification.ipynb   analisis lengkap + demo Gradio
data/            dataset CSV
models/          model terlatih (joblib), dibuat oleh notebook
report/          laporan lengkap (PDF)
requirements.txt
```
