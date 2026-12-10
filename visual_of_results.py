import matplotlib.pyplot as plt
import numpy as np

metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1-score",
    "Balanced Accuracy"
]

algorithm_one = [0.9718, 1.0000, 0.9130, 0.9545, 0.9565]
algorithm_two = [0.8873, 0.7778, 0.9130, 0.8400, 0.8940]

x = np.arange(len(metrics))
width = 0.35

plt.figure(figsize=(11, 6))

plt.bar(
    x - width / 2,
    algorithm_one,
    width,
    label="Algorithm 1 - Hierarchical"
)

plt.bar(
    x + width / 2,
    algorithm_two,
    width,
    label="Algorithm 2 - Weighted"
)

plt.title("Performance Comparison of Both Algorithms")
plt.xlabel("Evaluation Metrics")
plt.ylabel("Score")
plt.xticks(x, metrics, rotation=15)
plt.ylim(0, 1.1)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

plt.savefig("results/performance_comparison.png", dpi=300)

plt.show()
