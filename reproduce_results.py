from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent

METHODS = [
    "Local-only",
    "Centralized",
    "FedAvg",
    "FedProx",
    "SCAFFOLD"
]

def load_summary(path):
    return pd.read_csv(
        ROOT / path,
        header=[0, 1],
        index_col=0
    ).loc[METHODS]


def make_table(data, metrics):
    table = pd.DataFrame(index=METHODS)

    for column, label in metrics.items():
        table[label] = [
            f"{m*100:.2f} ± {s*100:.2f}"
            for m, s in zip(
                data[(column, "mean")],
                data[(column, "std")]
            )
        ]

    table.index.name = "Method"
    return table


# Load experimental results
heart = load_summary(
    "results/heart_disease/heart_disease_experiment_summary.csv"
)

isic = load_summary(
    "results/isic2019/isic_final_summary.csv"
)

# Reproduce Heart Disease results table
heart_table = make_table(heart, {
    "Mean Accuracy": "Mean Accuracy (%)",
    "Worst Accuracy": "Worst Accuracy (%)"
})

# Reproduce ISIC2019 results table
isic_table = make_table(isic, {
    "mean_accuracy": "Mean Accuracy (%)",
    "worst_accuracy": "Worst Accuracy (%)",
    "mean_balanced_accuracy": "Mean Balanced Accuracy (%)",
    "worst_balanced_accuracy": "Worst Balanced Accuracy (%)",
    "mean_f1": "Mean Macro F1 (%)"
})

# Display and save reproduced tables
for name, table in [
    ("heart", heart_table),
    ("isic", isic_table)
]:
    print("\n" + name.upper() + " RESULTS (mean ± std)")
    print(table.to_string())

    table.to_csv(
        ROOT / f"{name}_reproduced_table.csv"
    )
