# 任務 A｜用 AI 模擬中央極限定理

## 1. 模擬設定
* **模擬對象（母體）：** 公平的六面骰子（1～6 點出現機率各為 1/6，理論期望值為 3.5）
* **抽樣條件：**
  * 對照組：每組擲 **1** 次，重複 **1,000** 組
  * 實驗組 A：每組擲 **5** 次，重複 **1,000** 組
  * 實驗組 B：每組擲 **30** 次，重複 **1,000** 組
* **使用工具：** Python（`numpy`、`pandas`、`matplotlib`）
* **亂數種子：** `seed = 42`（確保結果可完全重現）
* **繳交檔案：**
  * 模擬資料：[clt_dice_simulation.csv](clt_dice_simulation.csv)
  * 執行程式碼：[code.py](code.py)

## 2. 模擬結果與圖表

### 描述性統計
| 抽樣組別 | 組數 (count) | 平均數 (mean) | 標準差 (std) | 最小值 (min) | 中位數 (50%) | 最大值 (max) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **n = 1** | 1,000 | 3.4880 | 1.7195 | 1.0000 | 4.0 | 6.0 |
| **n = 5** | 1,000 | 3.4902 | 0.7658 | 1.4000 | 3.4 | 6.0 |
| **n = 30** | 1,000 | 3.4972 | 0.3185 | 2.5667 | 3.5 | 4.5 |

### 直方圖比較
![中央極限定理模擬直方圖](clt_histograms.png)

## 3. 觀察與說明

1. **各張圖的中心大約在哪裡？**
   三張圖的中心位置都非常接近公平骰子的理論期望值 **3.5**：
   * **n = 1**：Mean = 3.49
   * **n = 5**：Mean = 3.49
   * **n = 30**：Mean = 3.50

2. **哪一張最集中？**
   **n = 30** 這一張最集中。從標準差（SD）與橫軸分佈範圍都可以看出明顯差異：
   * **n = 1**：標準差最大（SD = 1.72），數值均勻散落在 1 到 6 之間。
   * **n = 5**：標準差縮小至 SD = 0.77，數值開始往中間靠攏。
   * **n = 30**：標準差最小（SD = 0.32），絕大多數的樣本平均數都緊密集中在 2.5 到 4.5 之間。

3. **形狀有什麼變化？**
   * **n = 1**：呈現平坦的均勻分佈。
   * **n = 5**：開始從平坦變成中間高、兩邊低的對稱分佈，已經可以看出鐘形的雛形。
   * **n = 30**：形成一個非常明顯、瘦高且對稱的鐘形分佈（近似常態分配）。這驗證了中央極限定理：即使母體原本不是常態分配，只要樣本數夠大，樣本平均數的抽樣分配仍會趨近常態分配。

4. **圖上每一筆觀察值代表什麼？**
   每一張圖都由 1,000 筆觀察值（即 1,000 groups）組成，每一筆觀察值代表的是「**擲完一組 n 次骰子後，算出來的樣本平均數（Sample Mean）**」。

## 4. 實際使用的 Python 程式碼（`code.py`）

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

seed = 42
rng = np.random.default_rng(seed)

n_groups = 1000
sample_sizes = [1, 5, 30]
results = {}

for n in sample_sizes:
    rolls = rng.integers(1, 7, size=(n_groups, n))
    sample_means = rolls.mean(axis=1)
    results[f"n={n}"] = sample_means

df = pd.DataFrame(results)
df.to_csv("clt_dice_simulation.csv", index_label="Group")

stats = df.describe().T[['count', 'mean', 'std', 'min', '50%', 'max']]
print("=== 描述性統計結果 ===")
print(stats.round(4))

bins_dict = {
    1: np.arange(0.5, 6.6, 1.0),
    5: np.arange(0.9, 6.2, 0.2),
    30: np.linspace(1, 6, 26)
}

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
