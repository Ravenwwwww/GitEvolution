

import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re
import os

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取提交记录
df = pd.read_csv("results/commits.csv")

# 定义关键词
keywords = [
    "fix", "add", "update", "remove",
    "refactor", "test", "docs", "feature",
    "change", "improve", "bug", "release"
]

# 统计关键词出现次数
counter = Counter()

for message in df["提交信息"].dropna():
    message = message.lower()
    for word in keywords:
        pattern = r"\b" + re.escape(word) + r"\b"
        counter[word] += len(re.findall(pattern, message))

# 转换为表格
result = pd.DataFrame(
    counter.items(),
    columns=["关键词", "出现次数"]
).sort_values("出现次数", ascending=False)

# 保存统计结果
os.makedirs("results", exist_ok=True)
result.to_csv(
    "results/message_keywords.csv",
    index=False,
    encoding="utf-8-sig"
)

# 绘制柱状图
plt.figure(figsize=(11, 6))
plt.bar(result["关键词"], result["出现次数"])

plt.title("Flask项目提交信息关键词统计")
plt.xlabel("关键词")
plt.ylabel("出现次数")
plt.xticks(rotation=30)
plt.tight_layout()

os.makedirs("charts", exist_ok=True)
plt.savefig("charts/message_keywords.png", dpi=300)
plt.close()

print("========== 提交信息关键词分析完成 ==========")
print(result.to_string(index=False))
print("结果已保存至 results/message_keywords.csv")
print("图表已保存至 charts/message_keywords.png")
