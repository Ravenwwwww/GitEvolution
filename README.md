Flask 开源软件演化规律分析系统

一、项目简介

本项目基于 Python 和 Git 历史提交数据，对 Flask 开源项目进行分析，研究项目开发过程中的提交规律、开发者贡献情况以及代码变化趋势。

二、主要功能

1. Git 历史提交记录提取
2. 开发者贡献排名分析
3. 项目每月提交趋势分析
4. 年度代码增删变化分析
5. 提交信息关键词统计
6. 年度开发活动对比分析

三、开发环境

* 操作系统：Windows
* Python：3.10.9
* GitPython
* Pandas
* Matplotlib

四、项目结构

GitEvolution/
├── src/          # Python 源程序
├── charts/       # 分析图表
├── results/      # 分析数据
└── README.md

五、运行方法

安装依赖：

pip install GitPython pandas matplotlib

在项目根目录执行：

python src/main.py

程序将自动完成数据分析，并将统计结果保存至 results 文件夹，将图表保存至 charts 文件夹。

首次运行前，需要将 Flask Git 仓库克隆至 data/flask 目录，并运行数据采集程序。

六、项目说明

本项目使用 Git 历史提交信息作为数据来源，通过数据处理、统计分析和可视化方法，探索开源软件项目的演化规律。
