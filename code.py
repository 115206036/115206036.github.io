import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 設定亂數種子，確保結果可重現
seed = 42
rng = np.random.default_rng(seed)

n_groups = 1000
sample_sizes = [1, 5, 30]
results = {}

for n in sample_sizes:
    # 模擬擲骰子 (1~6)，形狀為 (1000組, 每組n次)
    rolls = rng.integers(1, 7, size=(n_groups, n))
    # 計算每一組的平均數
    sample_means = rolls.mean(axis=1)
    results[f"n={n}"] = sample_means

# 1. 存成模擬資料 CSV
df = pd.DataFrame(results)
df.to_csv("clt_dice_simulation.csv", index_label="Group")
print(df.describe())

# 2. 繪製三張並排的直方圖（統一 X 軸 1~6）
fig, axes = plt.subplots(1, 3, figsize=(15, 4), sharex=True)
bins = np.linspace(1, 6, 26)

for ax, n in zip(axes, sample_sizes):
    data = results[f"n={n}"]
    ax.hist(data, bins=bins, color="#4C78A8", edgecolor="white")
    ax.axvline(data.mean(), color="red", linestyle="--", label=f"Mean = {data.mean():.2f}")
    ax.set_title(f"n = {n} (1,000 groups)")
    ax.set_xlabel("Sample Mean")
    ax.set_ylabel("Frequency")
    ax.legend()

plt.tight_layout()
plt.savefig("clt_histograms.png", dpi=150)
plt.show()
