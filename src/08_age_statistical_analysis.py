import pandas as pd
from scipy.stats import kruskal
from pathlib import Path

#获取项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[1]

#设置数据路径
DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_cleaned.csv"
)

#读取清洗后的数据
df = pd.read_csv(DATA_PATH)

#计算每条广告记录的点击率
df = df[df["Impressions"] > 0].copy()
df["Ad_CTR"] = df["Clicks"] / df["Impressions"]

#按年龄分组，计算描述性统计
print("=====不同年龄群体点击率=====")

age_stats = df.groupby("age")["Ad_CTR"].agg(
    ["count", "mean", "median", "std"]
)

print(age_stats)

#提取每个年龄组的点击率
age_groups = []

for age, group in df.groupby("age"):
    age_groups.append(group["Ad_CTR"].values)

#Kruskal-Wallis H 检验
statistic, p_value = kruskal(*age_groups)

print("\n=====Kruskal-Wallis H 克沃检验=====")
print(f"H统计量:{statistic:.4f}")
print(f"P值:{p_value:.10f}")

#输出检验结果
if p_value < 0.05:
    print("结果：不同年龄组的点击率分布存在统计学显著差异。")
else:
    print("结果：没有发现不同年龄组的点击率分布存在统计学显著差异。")

#保存分析结果
OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "age_statistical_analysis.csv"
)

age_stats.to_csv(
    OUTPUT_PATH,
    encoding="utf-8-sig"
)

print("\n年龄群体统计结果已保存。")
