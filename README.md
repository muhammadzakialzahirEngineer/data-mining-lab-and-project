# 📊 Data Mining (Penambangan Data): Lab and Project

Kumpulan lab dan tugas praktikum **Penambangan Data (Data Mining)** berbasis Python dan Web Application.
This repository collects the lab assignments and course projects of a Machine Learning / Data Mining course series. Every project contains a Jupyter notebook (analysis, model comparison, final model), a project README and a `requirements.txt`. Courses 1, 3, 4, 5 and 6 also end with a **Gradio web app**, and Courses 3 to 6 include the written report (PDF).

> **Ringkasan (ID):** Repositori ini berisi proyek per course: EDA dan klasifikasi dataset penyakit (Course 1), prediksi harga berlian dengan regresi (Course 2), klasifikasi status server cloud (Course 3), segmentasi wine dengan clustering (Course 4), klasifikasi gambar fashion dengan deep learning (Course 5), dan sistem rekomendasi kursus (Course 6). Setiap notebook dilengkapi demo web Gradio dan laporan PDF.

---

## 📌 Projects

| Course | Project | Technique | Data | Notebook |
|---|---|---|---|---|
| 1 | [Disease dataset EDA and classification](Project%20Course%20%5B1%5D%20Exploratory%20Data%20Analysis%20for%20Machine%20Learning) | EDA, hypothesis tests, Logistic Regression / Random Forest / Gradient Boosting | 101 patient records (included) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B1%5D%20Exploratory%20Data%20Analysis%20for%20Machine%20Learning/Analisis_Zaki_Dataset_Penyakit.ipynb) |
| 2 | [Diamond price prediction](Project%20Course%20%5B2%5D%20Supervised%20Machine%20Learning%20Regression) | Linear regression: log transforms, polynomial + Ridge / Lasso | Diamonds, 53,940 rows (loaded from URL) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B2%5D%20Supervised%20Machine%20Learning%20Regression/diamond_price_regression.ipynb) |
| 3 | [Cloud server status classification](Project%20Course%20%5B3%5D%20Supervised%20Machine%20Learning%20Classification) | Supervised classification: KNN, SVM, Decision Tree | 600 server telemetry records (included) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B3%5D%20Supervised%20Machine%20Learning%20Classification/server_status_classification.ipynb) |
| 4 | [Wine segmentation](Project%20Course%20%5B4%5D%20Unsupervised%20Machine%20Learning) | Unsupervised: K-Means, Ward, Gaussian Mixture, DBSCAN, PCA | UCI Wine (built into scikit-learn) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B4%5D%20Unsupervised%20Machine%20Learning/wine_segmentation.ipynb) |
| 5 | [Fashion product categorisation](Project%20Course%20%5B5%5D%20Deep%20Learning%20and%20Reinforcement%20Learning) | Deep learning (Keras): MLP vs. CNN vs. CNN + BatchNorm + Dropout | Fashion-MNIST (downloaded automatically) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B5%5D%20Deep%20Learning%20and%20Reinforcement%20Learning/fashion_deep_learning.ipynb) |
| 6 | [Online course recommender](Project%20Course%20%5B6%5D%20Machine%20Learning%20Capstone) | Content-based, clustering, KNN, NMF, neural embeddings | Course dataset (not redistributed) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B6%5D%20Machine%20Learning%20Capstone/course_recommender.ipynb) |

## 🏆 Headline results

| Course | Final model | Result |
|---|---|---|
| 1 | Logistic Regression | 98.0% accuracy and macro F1 0.98 in repeated 5-fold CV; hypotheses H1 to H4 significant after Holm correction, negative control (sex) near chance. The data looks synthetic, so this is not clinical evidence |
| 2 | Log-log + polynomial (degree 2) + Ridge | Test R² 0.956, MAE about USD 383, 88.2% of predictions within ±20% of the true price; carat is the strongest price driver |
| 3 | Decision Tree (entropy, depth 4) | 96.7% test accuracy, macro F1 0.957; status is driven by average load, peak load and error count |
| 4 | K-Means, k = 3 | Silhouette 0.285, ARI 0.897; 172 of 178 wines grouped with their true cultivar without using labels |
| 5 | CNN (2 conv blocks) | 91.02% test accuracy vs. 88.02% for the dense baseline; 78.3% of images auto-tagged at 98.0% accuracy with a 0.90 confidence threshold |
| 6 | Neural-network embeddings (RMSE 0.832 in the original run) | Content-based methods return 8.5 to 15 new courses per user on average. These figures come from the project report because the data is not included here |

Details, limitations and next steps are in each project README.

## 🖥️ Web demos (Gradio)

Screenshots captured from the apps running from the notebooks.

| Course 1: disease classifier | Course 3: server status | Course 4: wine segment | Course 5: fashion classifier |
|---|---|---|---|
| <img src="Project%20Course%20%5B1%5D%20Exploratory%20Data%20Analysis%20for%20Machine%20Learning/assets/gradio_prediksi.png" width="240"> | <img src="Project%20Course%20%5B3%5D%20Supervised%20Machine%20Learning%20Classification/assets/gradio_prediksi_tunggal.png" width="240"> | <img src="Project%20Course%20%5B4%5D%20Unsupervised%20Machine%20Learning/assets/gradio_wine_segment.png" width="240"> | <img src="Project%20Course%20%5B5%5D%20Deep%20Learning%20and%20Reinforcement%20Learning/assets/gradio_fashion_sneaker.png" width="240"> |

Course 2 is a pure regression analysis without a web app. Course 6 includes a recommender app as well. Its screenshot is not included because the notebook needs the course dataset to run.

## 🗂️ Repository structure

```
.
├── README.md
├── Project Course [1] Exploratory Data Analysis for Machine Learning/     Analisis_Zaki_Dataset_Penyakit.ipynb, dataset_penyakit*.csv, model_penyakit.joblib, meta_model.json, assets/
├── Project Course [2] Supervised Machine Learning Regression/     diamond_price_regression.ipynb
├── Project Course [3] Supervised Machine Learning Classification/     server_status_classification.ipynb, data/, models/, assets/, report/
├── Project Course [4] Unsupervised Machine Learning/     wine_segmentation.ipynb, assets/, report/
├── Project Course [5] Deep Learning and Reinforcement Learning/     fashion_deep_learning.ipynb, models/, results/, examples/, assets/, report/
└── Project Course [6] Machine Learning Capstone/     course_recommender.ipynb, data/ (schema only), tools/, report/
```

## 🚀 Getting started

**Google Colab:** click the *Open in Colab* link of a project, then *Runtime > Run all*. The last cell starts the Gradio app (use `demo.launch(share=True)` for a public link). Courses 1, 3 and 5 download any missing data or trained models from this repository automatically.

**Locally:**

```bash
git clone https://github.com/muhammadzakialzahirEngineer/data-mining-lab-and-project.git
cd "data-mining-lab-and-project/Project Course [3]"   # or any other project folder
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook server_status_classification.ipynb
```

## 🛠️ Tech stack
Python, pandas, NumPy, SciPy, scikit-learn, TensorFlow/Keras, scikit-surprise, gensim, NLTK, Matplotlib, Seaborn, Gradio, Jupyter.

## 📝 Notes
- All notebooks use fixed random seeds. Tested with Python 3.12, scikit-learn 1.9, TensorFlow 2.22 and Gradio 6.34.
- Courses 1 to 5 are committed with their outputs, so results can be read directly on GitHub. Course 6 is committed without outputs: add the dataset (see [its data README](Project%20Course%20%5B6%5D%20Machine%20Learning%20Capstone/data/README.md)) and run it to reproduce.
- The models are decision-support tools, and each project README lists its limitations.

## 👤 Author
Muhammad Zaki Al Zahir
