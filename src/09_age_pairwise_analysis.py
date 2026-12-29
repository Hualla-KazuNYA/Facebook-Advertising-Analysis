import pandas as pd
from scipy.stats import mannwhitneyu
from statsmodels.stats.multitest import multipletests
from itertools import combinations
from pathlib import Path

#读取数据

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_cleaned.csv"
)

df = pd.read_csv(DATA_PATH)

#计算广告记录点击率

df = df[df["Impressions"] > 0].copy()
df["Ad_CTR"] = df["Clicks"] / df["Impressions"]

#按年龄分组

age_groups = {
    age: group["Ad_CTR"].values
    for age, group in df.groupby("age")
}

#两两比较

results = []

for age1, age2 in combinations(age_groups.keys(), 2):

    group1 = age_groups[age1]
    group2 = age_groups[age2]

    statistic, p_value = mannwhitneyu(
        group1,
        group2,
        alternative="two-sided"
    )

    results.append({
        "年龄组1": age1,
        "年龄组2": age2,
        "平均CTR_组1": group1.mean(),
        "平均CTR_组2": group2.mean(),
        "U统计量": statistic,
        "原始P值": p_value
    })

#Holm 多重比较校正

results_df = pd.DataFrame(results)

reject, corrected_p, _, _ = multipletests(
    results_df["原始P值"],
    method="holm",
    alpha=0.05
)

results_df["校正后P值"] = corrected_p
results_df["是否显著"] = reject

#输出结果

print("========== 年龄组两两比较 ==========")

print(results_df.to_string(index=False))

#保存结果

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "age_pairwise_analysis.csv"
)

results_df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n两两比较结果已保存。")
