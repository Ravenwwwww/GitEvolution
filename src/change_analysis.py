
import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取提交记录
df = pd.read_csv("results/commits.csv")

# 处理时间格式
df["提交时间"] = pd.to_datetime(
    df["提交时间"], utc=True
).dt.tz_localize(None)


# 按年份统计代码变化
df["年份"] = df["提交时间"].dt.year

yearly = df.groupby("年份").agg({
    "新增代码行数": "sum",
    "删除代码行数": "sum"
})

# 保存年度统计结果
os.makedirs("results", exist_ok=True)
yearly.to_csv("results/code_changes.csv", encoding="utf-8-sig")

# 绘制年度变化图
plt.figure(figsize=(12, 6))
yearly.plot(kind="bar", figsize=(12, 6), width=0.7)

plt.title("Flask项目年度代码增删变化")
plt.xlabel("年份")
plt.ylabel("代码行数")
plt.xticks(rotation=45)
plt.tight_layout()

os.makedirs("charts", exist_ok=True)
plt.savefig("charts/code_changes.png", dpi=300)
plt.close()

print("========== 代码变化分析完成 ==========")
print("累计新增代码：", df["新增代码行数"].sum())
print("累计删除代码：", df["删除代码行数"].sum())
print("统计年份：", len(yearly))
print("图表已保存至 charts/code_changes.png")
