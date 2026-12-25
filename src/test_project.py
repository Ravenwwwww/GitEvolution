
import unittest
import pandas as pd
import os


class ProjectTest(unittest.TestCase):

    def setUp(self):
        self.commits_path = "results/commits.csv"
        self.changes_path = "results/code_changes.csv"

    # 测试1：提交数据文件是否存在
    def test_commits_file(self):
        self.assertTrue(os.path.exists(self.commits_path))

    # 测试2：提交记录是否包含必要字段
    def test_commits_columns(self):
        df = pd.read_csv(self.commits_path)
        required = ["提交哈希", "作者", "提交时间",
                    "新增代码行数", "删除代码行数"]

        for column in required:
            self.assertIn(column, df.columns)

    # 测试3：提交记录是否为空
    def test_commits_not_empty(self):
        df = pd.read_csv(self.commits_path)
        self.assertGreater(len(df), 0)

    # 测试4：代码变化统计是否正确
    def test_code_changes(self):
        commits = pd.read_csv(self.commits_path)
        changes = pd.read_csv(self.changes_path, index_col=0)

        self.assertEqual(
            commits["新增代码行数"].sum(),
            changes["新增代码行数"].sum()
        )

        self.assertEqual(
            commits["删除代码行数"].sum(),
            changes["删除代码行数"].sum()
        )

    # 测试5：图表是否生成
    def test_charts_exist(self):
        charts = [
            "charts/developer_ranking.png",
            "charts/monthly_trend.png",
            "charts/code_changes.png"
        ]

        for chart in charts:
            self.assertTrue(os.path.exists(chart), chart)


if __name__ == "__main__":
    unittest.main(verbosity=2)

