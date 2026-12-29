# Segmenting Wines with Unsupervised Learning
**Course 4 – Unsupervised Learning**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B4%5D/wine_segmentation.ipynb)

Do natural product segments emerge from the chemistry of 178 Italian wines **without using labels**? Four clustering algorithms are compared (K-Means, Hierarchical/Ward, Gaussian Mixture, DBSCAN) with PCA for visualisation. The final K-Means model is served as a **Gradio web app**.

## Data
UCI Wine dataset (bundled with scikit-learn): 178 wines, 13 continuous chemical measurements, no missing values. The 3-class cultivar label is **excluded from training** and used only afterwards to validate cluster quality (Adjusted Rand Index). All features are standardised because the methods are distance/variance based (proline is in the hundreds, hue is around 1).

## Results
| Model | Clusters | Noise | Silhouette | Davies-Bouldin (lower better) | Calinski-Harabasz | ARI |
|---|---|---|---|---|---|---|
| **K-Means (k=3)** | 3 | 0 | 0.285 | **1.389** | **70.9** | **0.897** |
| Hierarchical (Ward) | 3 | 0 | 0.277 | 1.419 | 67.6 | 0.790 |
| Gaussian Mixture | 3 | 0 | 0.284 | 1.394 | 70.7 | 0.880 |
| DBSCAN (eps 1.6) | 3 | 162 | n/a* | n/a* | n/a* | n/a* |

\* DBSCAN labels 91% of wines as noise, so its metrics (computed on 16 points) are not comparable.

**Recommended model: K-Means, k = 3** (silhouette peaks at k = 3). 172 of 178 wines (96.6%) are grouped with their true cultivar.

| Segment | Size | Profile | Reading |
|---|---|---|---|
| A - Light and mild | 65 (36.5%) | lowest alcohol (12.25%), low colour intensity, proline 510 | everyday / entry range |
| B - Phenol-poor, intense colour | 51 (28.7%) | lowest flavanoids (0.82), highest malic acid (3.31), colour intensity 7.23 | niche / specialty |
| C - Rich and full-bodied | 62 (34.8%) | highest proline (1100), alcohol 13.68%, flavanoids 3.00 | premium tier |

## Key findings
- PCA: PC1 explains 36.2% and PC2 19.2% of the variance; 10 components are needed for 95%. PC1 is a "phenolic richness" axis (flavanoids, total phenols, OD280/OD315).
- Proline, flavanoids, colour intensity and alcohol are the most discriminating variables.
- Separation is moderate (silhouette about 0.28), and the Gaussian-Mixture BIC prefers 2 components, so two groups overlap somewhat.

## Web demo (Gradio)
Enter the 13 lab measurements (sliders default to dataset means). The app assigns the nearest centroid, shows soft scores, flags **borderline** wines (small margin to the second-closest segment), and marks the wine on the PCA map. Three examples are the segment centroids.

## Limitations and next steps
Small dataset (178 wines): validate on larger samples. Next: stability tests (bootstrap, multi-seed), a reduced 4-6 feature panel, t-SNE/UMAP and soft clustering for uncertain wines, and enrichment with sensory, price and sales data.

## App screenshot (after running)
Captured from the Gradio app running from this notebook (example: the "Rich and full-bodied" segment centroid).

![Wine segmentation app](assets/gradio_wine_segment.png)

## Structure
```
wine_segmentation.ipynb   full analysis + Gradio app
report/          full report (PDF)
requirements.txt
```
