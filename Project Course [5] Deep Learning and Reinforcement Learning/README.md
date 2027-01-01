# Automated Fashion Product Categorisation with Deep Learning
**Course 5 – Deep Learning and Reinforcement Learning (supervised image classification, Keras)**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/muhammadzakialzahirEngineer/data-mining-lab-and-project/blob/main/Project%20Course%20%5B5%5D/fashion_deep_learning.ipynb)

An online retailer wants to tag product photos automatically. The notebook classifies **Fashion-MNIST** images into 10 categories, compares three Keras models, and serves the best one as a **Gradio web app** that flags low-confidence predictions for human review.

## Data
Fashion-MNIST (Zalando Research): 70,000 grayscale 28x28 images, 10 balanced classes (T-shirt/top, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot). No missing values or duplicate images; about 50% of pixels are background. Pixels are scaled to 0-1. The 60,000 training images are split (seed 42) into 50,000 train and 10,000 validation; the 10,000 test images are used only for the final report.

## Models
All use Adam (1e-3), batch size 128, early stopping on validation loss (patience 4, max 15 epochs).

| Model | Architecture | Params | Val. acc. | **Test acc.** | CPU time |
|---|---|---|---|---|---|
| A: Dense (MLP) | Dense 256, Dense 128 | 235,146 | 88.98% | 88.02% | 32 s |
| **B: CNN** | 2 x (Conv + MaxPool), Dense 128 | 421,642 | 91.58% | **91.02%** | 204 s |
| C: CNN + BatchNorm + Dropout | B + BatchNorm, Dropout 0.25 / 0.4 | 421,930 | 90.89% | 90.13% | 613 s |

**Recommended: Model B.** It has the lowest validation loss, about 3 points more test accuracy than the baseline, and trains in about a third of Model C's time. Adding BatchNorm and Dropout did not help in this experiment.

## Key findings
- Convolutions matter: the error rate drops from 11.98% to 8.98% (about a quarter fewer errors).
- **Shirt** is the hardest class (76.4% recall), confused with T-shirt/top (88 images), Pullover (62) and Coat (49). Trouser, Sandal and Bag exceed 98% recall.
- Human-in-the-loop: accepting predictions with confidence of at least 0.90 covers 78.3% of test images at 98.0% accuracy; the rest should be reviewed. (Threshold chosen on validation: 78.9% coverage at 98.4%.)

## Web demo (Gradio)
Upload a product image or pick an example. It is converted to 28x28 grayscale, contrast-stretched and classified. Tick *Invert colours* for a dark item on a white background. The app shows the top class probabilities and either "confident" or "send to a human reviewer".

## Run
By default the notebook **loads the trained models and histories** from `models/` and `results/` (runs in about a minute). In Google Colab, missing model files are downloaded from this GitHub repository automatically (if they cannot be found, the notebook switches to training from scratch). Set `RETRAIN = True` in the second code cell to train from scratch (about 15 minutes on a laptop CPU; numbers may differ slightly).

## Limitations and next steps
Images are small, grayscale, centred and clean; real catalogue photos will do worse (not tested). One seed per model, so the gap between B and C may not be stable. Next: data augmentation, tuning and optimizer comparison over several seeds, transfer learning on higher-resolution colour images, confidence calibration, and a pilot on real catalogue images.

## App screenshots (after running)
Captured from the Gradio app running from this notebook.

**Confident prediction** (Sneaker example):

![Sneaker prediction](assets/gradio_fashion_sneaker.png)

**Shirt example**, the hardest class:

![Shirt prediction](assets/gradio_fashion_shirt.png)

## Structure
```
fashion_deep_learning.ipynb   analysis + Gradio app
models/          trained Keras models (A, B, C)
results/         training histories and metrics (JSON)
examples/        sample images for the web demo
report/          full report (PDF)
requirements.txt
```
