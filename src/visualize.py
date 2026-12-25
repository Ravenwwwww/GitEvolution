
import pandas as pd
import matplotlib.pyplot as plt
import os

# 中文显示设置
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取提交数据
df = pd.read_csv("results/commits.csv")
df["提交时间"] = pd.to_datetime(df["提交时间"], utc=True).dt.tz_localize(None)

os.makedirs("charts", exist_ok=True)

# ==========================
# 1. 开发者贡献排名
# ==========================
author_counts = df["作者"].value_counts().head(10)

plt.figure(figsize=(10, 6))
author_counts.sort_values().plot(kind="barh")
plt.title("Flask项目开发者贡献排名")
plt.xlabel("提交次数")
plt.ylabel("开发者")
plt.tight_layout()
plt.savefig("charts/developer_ranking.png", dpi=300)
plt.close()

# ==========================
# 2. 每月提交趋势
# ==========================
df["月份"] = df["提交时间"].dt.to_period("M")
monthly_counts = df.groupby("月份").size()

plt.figure(figsize=(12, 6))
monthly_counts.plot(kind="line", marker="o")
plt.title("Flask项目每月提交趋势")
plt.xlabel("月份")
plt.ylabel("提交次数")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/monthly_trend.png", dpi=300)
plt.close()

print("========== 可视化分析完成 ==========")
print("已生成开发者贡献排名图")
print("已生成每月提交趋势图")
print("图片保存在 charts 文件夹中")

