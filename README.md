# 📊 Data Mining (Penambangan Data): Lab and Project

Kumpulan lab dan tugas praktikum **Penambangan Data (Data Mining)** berbasis Python dan Web Application.
This repository collects the lab assignments and course projects of a Machine Learning / Data Mining course series. Every project from Course 3 onwards contains a Jupyter notebook (analysis, model comparison, final model) that ends with a **Gradio web app**, a project README, the written report, and a `requirements.txt`.

> **Ringkasan (ID):** Repositori ini berisi proyek per course: klasifikasi status server cloud (Course 3), segmentasi wine dengan clustering (Course 4), klasifikasi gambar fashion dengan deep learning (Course 5), dan sistem rekomendasi kursus (Course 6). Setiap notebook dilengkapi demo web Gradio dan laporan PDF.

---

## 📌 Projects

| Course | Project | Technique | Data | Notebook |
|---|---|---|---|---|
| 1 | [Project Course [1]](Project%20Course%20%5B1%5D) | see folder | see folder | see folder |
| 2 | [Project Course [2]](Project%20Course%20%5B2%5D) | see folder | see folder | see folder |
| 3 | [Cloud server status classification](Project%20Course%20%5B3%5D) | Supervised classification: KNN, SVM, Decision Tree | 600 server telemetry records (included) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B3%5D/server_status_classification.ipynb) |
| 4 | [Wine segmentation](Project%20Course%20%5B4%5D) | Unsupervised: K-Means, Ward, Gaussian Mixture, DBSCAN, PCA | UCI Wine (built into scikit-learn) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B4%5D/wine_segmentation.ipynb) |
| 5 | [Fashion product categorisation](Project%20Course%20%5B5%5D) | Deep learning (Keras): MLP vs. CNN vs. CNN + BatchNorm + Dropout | Fashion-MNIST (downloaded automatically) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B5%5D/fashion_deep_learning.ipynb) |
| 6 | [Online course recommender](Project%20Course%20%5B6%5D) | Content-based, clustering, KNN, NMF, neural embeddings | Course dataset (not redistributed) | [Open in Colab](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B6%5D/course_recommender.ipynb) |

## 🏆 Headline results

| Course | Final model | Result |
|---|---|---|
| 3 | Decision Tree (entropy, depth 4) | 96.7% test accuracy, macro F1 0.957; status is driven by average load, peak load and error count |
| 4 | K-Means, k = 3 | Silhouette 0.285, ARI 0.897; 172 of 178 wines grouped with their true cultivar without using labels |
| 5 | CNN (2 conv blocks) | 91.02% test accuracy vs. 88.02% for the dense baseline; 78.3% of images auto-tagged at 98.0% accuracy with a 0.90 confidence threshold |
| 6 | Neural-network embeddings (RMSE 0.832 in the original run) | Content-based methods return 8.5 to 15 new courses per user on average. These figures come from the project report because the data is not included here |

Details, limitations and next steps are in each project README.

## 🖥️ Web demos (Gradio)

Screenshots captured from the apps running from the notebooks.

| Course 3: server status | Course 4: wine segment | Course 5: fashion classifier |
|---|---|---|
| <img src="Project%20Course%20%5B3%5D/assets/gradio_prediksi_tunggal.png" width="300"> | <img src="Project%20Course%20%5B4%5D/assets/gradio_wine_segment.png" width="300"> | <img src="Project%20Course%20%5B5%5D/assets/gradio_fashion_sneaker.png" width="300"> |

Course 6 includes a recommender app as well. Its screenshot is not included because the notebook needs the course dataset to run.

## 🗂️ Repository structure

```
.
├── README.md
├── Project Course [1]/
├── Project Course [2]/
├── Project Course [3]/     server_status_classification.ipynb, data/, models/, assets/, report/
├── Project Course [4]/     wine_segmentation.ipynb, assets/, report/
├── Project Course [5]/     fashion_deep_learning.ipynb, models/, results/, examples/, assets/, report/
└── Project Course [6]/     course_recommender.ipynb, data/ (schema only), tools/, report/
```

## 🚀 Getting started

**Google Colab:** click the *Open in Colab* link of a project, then *Runtime > Run all*. The last cell starts the Gradio app (use `demo.launch(share=True)` for a public link). Courses 3 and 5 download any missing data or trained models from this repository automatically.

**Locally:**

```bash
git clone https://github.com/muhammadzakialzahirEngineer/data-mining-lab-and-project.git
cd "data-mining-lab-and-project/Project Course [3]"
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook server_status_classification.ipynb
```

## 🛠️ Tech stack
Python, pandas, NumPy, scikit-learn, TensorFlow/Keras, scikit-surprise, gensim, NLTK, Matplotlib, Seaborn, Gradio, Jupyter.

## 📝 Notes
- All notebooks use fixed random seeds. Tested with Python 3.12, scikit-learn 1.9, TensorFlow 2.22 and Gradio 6.34.
- Courses 3, 4 and 5 are committed with their outputs, so results can be read directly on GitHub. Course 6 is committed without outputs: add the dataset (see [its data README](Project%20Course%20%5B6%5D/data/README.md)) and run it to reproduce.
- The models are decision-support tools, and each project README lists its limitations.

## 👤 Author
Muhammad Zaki Al Zahir
