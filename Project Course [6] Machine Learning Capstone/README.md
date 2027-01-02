# Build a Personalized Online Course Recommender System with Machine Learning
**Course 6 – Machine Learning Capstone**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B6%5D/course_recommender.ipynb)

Learners face choice overload on large course platforms. This project compares content-based and collaborative-filtering approaches for recommending **unseen** courses, and ends with a **Gradio app**.

## Important: data is not included
The notebook needs three CSV files in `data/` (schema in [`data/README.md`](data/README.md)): `course_genre.csv`, `course_processed.csv`, `ratings.csv`. They are the capstone course data and are not redistributed here. To check that every cell runs without them, generate **synthetic** stand-ins:

```bash
python tools/make_synthetic_data.py
```

Metrics from synthetic data are meaningless. The notebook is committed **without outputs**; run it with the real data to produce your own results.

In Google Colab, upload the three CSV files into a `data/` folder (left sidebar, Files) before running the notebook.

## Approaches
| Family | Method | Key settings |
|---|---|---|
| Content-based | User profile x genre vectors | score threshold 30 |
| Content-based | Course similarity (title + description, nouns only, bag of words, cosine) | similarity threshold 0.6 |
| Content-based | Clustering of user profiles (StandardScaler, PCA 9 components, K-Means) | k = 8, popular = more than 500 enrollments in cluster |
| Collaborative | Item-based KNN (Surprise, cosine) | default k = 40 |
| Collaborative | NMF (Surprise) | 32 factors, regularisation 0.2 |
| Collaborative | Neural-network embeddings (Keras `RecommenderNet`) | 16-dim embeddings + bias, early stopping |
| Collaborative | Ridge regression on the learned embeddings | alpha = 1 |

Content-based methods aim for fewer than 20 recommendations per user on average. Collaborative models share one 70/30 split (`random_state=123`) and are scored by test RMSE against a global-mean baseline.

## Results reported in the original capstone run
| Item | Result |
|---|---|
| Data | 307 courses, 14 genres, 233,306 enrollments, 33,901 users |
| Avg new courses per user | 9.9 (user profile), 8.5 (course similarity), 15.0 (clustering) |
| Test RMSE | neural network **0.832**, Ridge on embeddings 0.836, KNN 0.895, NMF 0.907; global-mean baseline 0.817 |

The neural network is the best learned model, but no model beats the global-mean baseline because ratings 3, 4 and 5 are almost equally frequent, so the hypothesis that latent-factor models beat KNN is only partly supported. These figures come from the project report, not from this repository's code.

## Web demo (Gradio)
Pick the courses you have taken, choose a method (genre profile, course-text similarity, or co-enrollment item-based collaborative) and the number of recommendations; the app returns a ranked table with scores and genres.

## Next steps
Hybrid content + collaborative model, ranking metrics (precision@k, recall@k), cold-start handling (about a quarter of users took a single course), and deployment.

## Notes
`scikit-surprise` compiles C extensions; if installation fails, try `pip install "numpy<2"` first, or use Google Colab.

## Structure
```
course_recommender.ipynb              analysis + Gradio app (no stored outputs)
data/README.md              expected files and schema
tools/make_synthetic_data.py   synthetic stand-in data for smoke tests
report/          full capstone report (PDF)
requirements.txt
```
