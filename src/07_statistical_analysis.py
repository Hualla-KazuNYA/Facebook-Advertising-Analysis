import pandas as pd
from scipy.stats import mannwhitneyu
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

#按性别拆分点击率数据
male_ctr = df.loc[df["gender"] == "M", "Ad_CTR"]
female_ctr = df.loc[df["gender"] == "F", "Ad_CTR"]

#输出描述性统计
print("========== 性别点击率描述性统计 ==========")

print("\n男性广告记录:")
print(male_ctr.describe())

print("\n女性广告记录:")
print(female_ctr.describe())

#Mann-Whitney U 检验
statistic, p_value = mannwhitneyu(
    male_ctr,
    female_ctr,
    alternative="two-sided"
)

print("\n========== Mann-Whitney U 检验 ==========")
print(f"U统计量:{statistic:.4f}")
print(f"P值:{p_value:.6f}")

#根据 P 值进行解释
if p_value < 0.05:
    print("结果：两组广告记录的点击率分布存在统计学显著差异。")
else:
    print("结果：没有发现两组广告记录的点击率分布存在统计学显著差异。")
