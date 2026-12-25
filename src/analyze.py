# -*- coding: utf-8 -*-
import git
import pandas as pd
import os

# Git 仓库路径
REPO_PATH = "data/flask"

# 打开仓库
repo = git.Repo(REPO_PATH)

# 获取所有提交记录
commits = []

for commit in repo.iter_commits():
    commits.append({
        "提交哈希": commit.hexsha[:8],
        "作者": commit.author.name,
        "提交时间": commit.committed_datetime,
        "提交信息": commit.message.strip().split("\n")[0],
        "新增代码行数": commit.stats.total["insertions"],
        "删除代码行数": commit.stats.total["deletions"]
    })

# 转换为 DataFrame
df = pd.DataFrame(commits)

# 保存 CSV
os.makedirs("results", exist_ok=True)
df.to_csv("results/commits.csv", index=False, encoding="utf-8-sig")

print("========== 提交记录分析完成 ==========")
print("总提交次数：", len(df))
print("参与开发人数：", df["作者"].nunique())
print("累计新增代码行数：", df["新增代码行数"].sum())
print("累计删除代码行数：", df["删除代码行数"].sum())
print("\n前五条提交记录：")
print(df.head())

