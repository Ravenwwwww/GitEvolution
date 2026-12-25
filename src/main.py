
import subprocess
import sys

scripts = [
    "src/analyze.py",
    "src/visualize.py",
    "src/change_analysis.py",
    "src/message_analysis.py",
    "src/year_analysis.py"
]

print("========== Flask开源软件演化分析系统 ==========")

for script in scripts:
    print(f"\n正在运行：{script}")

    result = subprocess.run(
        [sys.executable, script]
    )

    if result.returncode != 0:
        print(f"执行失败：{script}")
        sys.exit(1)

print("\n========== 全部分析任务完成 ==========")
print("请查看 results 和 charts 文件夹。")

