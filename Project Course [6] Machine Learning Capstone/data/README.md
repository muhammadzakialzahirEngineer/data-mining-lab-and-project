# Data folder

Put the three course data files here (they are **not** redistributed in this repository):

| File | Columns |
|---|---|
| `course_genre.csv` | `COURSE_ID`, `TITLE`, then 14 genre columns with 0/1 values (`Database`, `Python`, `CloudComputing`, `DataAnalysis`, `Containers`, `MachineLearning`, `ComputerVision`, `DataScience`, `BigData`, `Chatbot`, `R`, `BackendDev`, `FrontendDev`, `Blockchain`) |
| `course_processed.csv` | `COURSE_ID`, `TITLE`, `DESCRIPTION` |
| `ratings.csv` | `user`, `item` (a `COURSE_ID`), `rating` (3 to 5) |

No real data yet? Generate synthetic files with the same schema to smoke-test the notebook:

```bash
python tools/make_synthetic_data.py
```

Metrics computed from synthetic data are meaningless.
