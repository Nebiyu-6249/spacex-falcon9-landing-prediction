"""Step 8 - predictive analysis: which model best predicts first-stage landing?"""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix
from common import fetch, OUT

data = pd.read_csv(fetch("dataset_part_2.csv"))
X = pd.read_csv(fetch("dataset_part_3.csv"))
Y = data["Class"].to_numpy()
X = StandardScaler().fit_transform(X)
Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.2, random_state=2)
print("train/test:", Xtr.shape, Xte.shape, "| test positives:", int(yte.sum()), "of", len(yte))

models = {
    "Logistic Regression": (LogisticRegression(max_iter=1000), {"C": [0.01, 0.1, 1], "penalty": ["l2"], "solver": ["lbfgs"]}),
    "SVM": (SVC(), {"kernel": ["linear", "rbf", "poly", "sigmoid"], "C": np.logspace(-3, 3, 5), "gamma": np.logspace(-3, 3, 5)}),
    "Decision Tree": (DecisionTreeClassifier(random_state=2), {"criterion": ["gini", "entropy"], "splitter": ["best", "random"],
        "max_depth": [2 * n for n in range(1, 10)], "max_features": ["sqrt"], "min_samples_leaf": [1, 2, 4], "min_samples_split": [2, 5, 10]}),
    "KNN": (KNeighborsClassifier(), {"n_neighbors": list(range(1, 11)), "algorithm": ["auto", "ball_tree", "kd_tree", "brute"], "p": [1, 2]}),
}
rows, fitted = [], {}
for name, (est, grid) in models.items():
    gs = GridSearchCV(est, grid, cv=10).fit(Xtr, ytr)
    acc = gs.score(Xte, yte)
    fitted[name] = gs
    rows.append((name, gs.best_score_, acc))
    print("\n%s\n  best params: %s\n  CV accuracy: %.4f\n  test accuracy: %.4f" % (name, gs.best_params_, gs.best_score_, acc))
res = pd.DataFrame(rows, columns=["model", "cv_accuracy", "test_accuracy"])
print("\n", res.round(4).to_string(index=False))
res.to_csv(f"{OUT}/model_results.csv", index=False)
best = res.sort_values(["test_accuracy", "cv_accuracy"], ascending=False).iloc[0]["model"]
print("best model by test accuracy (ties broken by CV):", best)

fig, axs = plt.subplots(1, 4, figsize=(16, 3.6))
for ax, (name, gs) in zip(axs, fitted.items()):
    cm = confusion_matrix(yte, gs.predict(Xte))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False, ax=ax,
                xticklabels=["did not land", "landed"], yticklabels=["did not land", "landed"])
    ax.set_title(f"{name}\n{gs.score(Xte, yte):.3f}"); ax.set_xlabel("predicted"); ax.set_ylabel("true")
    print(name, "confusion matrix [[TN FP],[FN TP]]:", cm.tolist())
plt.tight_layout(); plt.savefig(f"{OUT}/confusion_matrices.png", dpi=110)
plt.figure(figsize=(6, 3.6)); plt.bar(res["model"], res["test_accuracy"], color="#2a6fbb"); plt.ylim(0, 1)
plt.ylabel("Test accuracy"); plt.xticks(rotation=15); plt.tight_layout(); plt.savefig(f"{OUT}/model_accuracy.png", dpi=110)
