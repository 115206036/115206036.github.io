import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. 設定亂數種子與模擬參數
seed = 42
rng = np.random.default_rng(seed)

n_groups = 1000
sample_sizes = [1, 5, 30]
results = {}

# 2. 進行模擬：公平六面骰子 (1~6 點)
for n in sample_sizes:
    # 產生 (1000 組, 每組 n 次) 的擲骰子結果
    rolls = rng.integers(1, 7, size=(n_groups, n))
    # 計算每一組的樣本平均數
    sample_means = rolls.mean(axis=1)
    results[f"n={n}"] = sample_means

# 3. 匯出模擬資料為 CSV 檔
df = pd.DataFrame(results)
df.to_csv("clt_dice_simulation.csv", index_label="Group")

# 印出各組描述性統計，方便寫入 GitHub 報告
stats = df.describe().T[['count', 'mean', 'std', 'min', '50%', 'max']]
print("=== 描述性統計結果 ===")
print(stats.round(4))

# 4. 針對不同 n 設定剛好對齊的組距 (bins)，消除長條之間的空隙
bins_dict = {
    1: np.arange(0.5, 6.6, 1.0),   # n=1: 寬度 1.0，剛好包住整數 1~6
    5: np.arange(0.9, 6.2, 0.2),   # n=5: 寬度 0.2，對齊 0.2 的倍數
    30: np.linspace(1, 6, 26)      # n=30: 1~6 之間切分 25 個區間
}

# 5. 繪製三張並排的直方圖（統一 X 軸 1~6 方便比較）
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharex=True)

for ax, n in zip(axes, sample_sizes):
    data = results[f"n={n}"]
    mean_val = data.mean()
    std_val = data.std(ddof=1)
    
    ax.hist(data, bins=bins_dict[n], color="#4C78A8", edgecolor="white", linewidth=0.8)
    ax.axvline(mean_val, color="#E45756", linestyle="--", linewidth=1.8, 
               label=f"Mean = {mean_val:.2f}\nSD = {std_val:.2f}")
    ax.set_title(f"n = {n} (1,000 groups)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Sample Mean", fontsize=11)
    ax.set_ylabel("Frequency", fontsize=11)
    ax.set_xlim(0.5, 6.5)
    ax.set_xticks([1, 2, 3, 4, 5, 6])
    ax.legend(loc="upper right")
    ax.grid(axis="y", linestyle=":", alpha=0.5)

plt.suptitle("Central Limit Theorem Simulation: Fair Dice (seed=42)", fontsize=15, y=1.02)
plt.tight_layout()
plt.savefig("clt_histograms.png", dpi=150, bbox_inches="tight")
plt.show()
