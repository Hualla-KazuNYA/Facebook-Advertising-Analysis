
import pandas as pd
from scipy.stats import kruskal

# 1. 读取清洗后的数据
df = pd.read_csv("data/processed/advertising_cleaned.csv")

# 2. 计算每条广告记录的点击率
df = df[df["Impressions"] > 0].copy()
df["Ad_CTR"] = df["Clicks"] / df["Impressions"]

# 3. 按年龄分组，计算描述性统计
print("========== 不同年龄群体点击率 ==========")

age_stats = df.groupby("age")["Ad_CTR"].agg(
    ["count", "mean", "median", "std"]
)

print(age_stats)

# 4. 提取每个年龄组的点击率
age_groups = []

for age, group in df.groupby("age"):
    age_groups.append(group["Ad_CTR"].values)

# 5. Kruskal-Wallis H 检验
statistic, p_value = kruskal(*age_groups)

print("\n========== Kruskal-Wallis H 检验 ==========")
print(f"H统计量：{statistic:.4f}")
print(f"P值：{p_value:.10f}")

# 6. 输出检验结果
if p_value < 0.05:
    print("结果：不同年龄组的点击率分布存在统计学显著差异。")
else:
    print("结果：没有发现不同年龄组的点击率分布存在统计学显著差异。")

# 7. 保存分析结果
age_stats.to_csv(
    "data/processed/age_statistical_analysis.csv",
    encoding="utf-8-sig"
)

print("\n年龄群体统计结果已保存。")
