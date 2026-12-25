

import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取提交数据
df = pd.read_csv("results/commits.csv")

df["提交时间"] = pd.to_datetime(
    df["提交时间"], utc=True
).dt.tz_localize(None)

# 提取年份
df["年份"] = df["提交时间"].dt.year

# 按年份统计
yearly = df.groupby("年份").agg({
    "提交哈希": "count",
    "作者": "nunique",
    "新增代码行数": "sum",
    "删除代码行数": "sum"
})

yearly.columns = [
    "提交次数",
    "参与开发人数",
    "新增代码行数",
    "删除代码行数"
]

# 保存数据
os.makedirs("results", exist_ok=True)
yearly.to_csv(
    "results/year_analysis.csv",
    encoding="utf-8-sig"
)

# 绘制年度提交次数
plt.figure(figsize=(12, 6))
yearly["提交次数"].plot(kind="bar")

plt.title("Flask项目年度提交次数对比")
plt.xlabel("年份")
plt.ylabel("提交次数")
plt.xticks(rotation=45)
plt.tight_layout()

os.makedirs("charts", exist_ok=True)
plt.savefig("charts/year_commits.png", dpi=300)
plt.close()

# 绘制年度开发者人数
plt.figure(figsize=(12, 6))
yearly["参与开发人数"].plot(kind="bar")

plt.title("Flask项目年度参与开发人数")
plt.xlabel("年份")
plt.ylabel("开发者人数")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/year_developers.png", dpi=300)
plt.close()

print("========== 年度开发活动分析完成 ==========")
print(yearly.to_string())
print("\n统计结果已保存至 results/year_analysis.csv")
print("年度图表已保存至 charts 文件夹")
