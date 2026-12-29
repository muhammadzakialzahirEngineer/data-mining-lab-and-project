"""Generate a SYNTHETIC stand-in dataset with the same schema as the course data.

Use it only to smoke-test the notebook (check that every cell runs) when you do not
have the real files. All numbers produced from this data are meaningless.

    python tools/make_synthetic_data.py            # writes data/*.csv + data/SYNTHETIC_DATA.txt
    python tools/make_synthetic_data.py my_folder  # custom output folder
"""
import sys, os
import numpy as np, pandas as pd

GENRES = ["Database", "Python", "CloudComputing", "DataAnalysis", "Containers", "MachineLearning",
          "ComputerVision", "DataScience", "BigData", "Chatbot", "R", "BackendDev", "FrontendDev", "Blockchain"]
NOUNS = {g: w.split() for g, w in {
    "Database": "database table query index transaction schema server record",
    "Python": "python script function module library notebook package program",
    "CloudComputing": "cloud server instance storage deployment service region network",
    "DataAnalysis": "analysis dataset chart report statistics visualization spreadsheet insight",
    "Containers": "container image docker cluster pod registry kubernetes orchestration",
    "MachineLearning": "model algorithm training regression classifier feature prediction accuracy",
    "ComputerVision": "image vision camera detection pixel object recognition filter",
    "DataScience": "data science methodology question hypothesis experiment tool analysis",
    "BigData": "hadoop spark cluster pipeline stream batch warehouse processing",
    "Chatbot": "chatbot dialog intent assistant conversation message language bot",
    "R": "rstudio dataframe package plot tidyverse statistics script",
    "BackendDev": "microservice api java application endpoint framework backend service",
    "FrontendDev": "browser page javascript interface component style layout frontend",
    "Blockchain": "blockchain ledger contract transaction network node token wallet"}.items()}
GENERIC = "learn build course introduction fundamentals practice project skills hands tools concepts".split()

def main(out="data", n_courses=307, n_courses_rated=126, n_users=4000, seed=7):
    rng = np.random.default_rng(seed)
    os.makedirs(out, exist_ok=True)
    ids = [f"SYN{str(i).zfill(4)}" for i in range(n_courses)]
    G = np.zeros((n_courses, len(GENRES)), dtype=int)
    titles, descs = [], []
    for c in range(n_courses):
        gs = rng.choice(len(GENRES), size=rng.integers(1, 4), replace=False)
        G[c, gs] = 1
        words = [w for g in gs for w in NOUNS[GENRES[g]]]
        titles.append(" ".join(rng.choice(words, 2, replace=False)) + " " + rng.choice(GENERIC) + f" {c}")
        descs.append(" ".join(rng.choice(words + GENERIC, 30)).capitalize() + ".")
    genre = pd.DataFrame(G, columns=GENRES); genre.insert(0, "TITLE", titles); genre.insert(0, "COURSE_ID", ids)
    text = pd.DataFrame({"COURSE_ID": ids, "TITLE": titles, "DESCRIPTION": descs})
    rated = rng.choice(n_courses, n_courses_rated, replace=False)
    pop = 1.0 / (np.arange(1, n_courses_rated + 1) ** 0.9); pop /= pop.sum()
    rows = []
    for u in range(n_users):
        k = min(n_courses_rated, 1 + rng.geometric(1 / 6.5))
        items = rng.choice(n_courses_rated, k, replace=False, p=pop)
        for it in items:
            rows.append((10_000 + u, ids[rated[it]], int(rng.choice([3, 4, 5], p=[.3, .35, .35]))))
    ratings = pd.DataFrame(rows, columns=["user", "item", "rating"])
    genre.to_csv(f"{out}/course_genre.csv", index=False)
    text.to_csv(f"{out}/course_processed.csv", index=False)
    ratings.to_csv(f"{out}/ratings.csv", index=False)
    open(f"{out}/SYNTHETIC_DATA.txt", "w").write("These CSV files are synthetic stand-ins. Do not report any metric computed from them.\n")
    print(f"Wrote SYNTHETIC data to {out}/: {n_courses} courses, {ratings.user.nunique()} users, {len(ratings)} ratings")

if __name__ == "__main__":
    main(*(sys.argv[1:2] or ["data"]))
