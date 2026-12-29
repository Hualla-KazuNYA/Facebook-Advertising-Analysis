
import pandas as pd
from pathlib import Path
import numpy as np

# =====================================
# 1. 读取清洗后的数据
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_cleaned.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_with_kpis.csv"
)

df = pd.read_csv(INPUT_PATH)

# =====================================
# 2. 计算广告核心指标
# =====================================

# CTR：点击率
df["CTR"] = np.where(
    df["Impressions"] > 0,
    df["Clicks"] / df["Impressions"],
    np.nan
)

# CPC：平均点击成本
df["CPC"] = np.where(
    df["Clicks"] > 0,
    df["Spent"] / df["Clicks"],
    np.nan
)

# CPM：千次曝光成本
df["CPM"] = np.where(
    df["Impressions"] > 0,
    df["Spent"] / df["Impressions"] * 1000,
    np.nan
)

# CVR：获批转化率
df["CVR"] = np.where(
    df["Clicks"] > 0,
    df["Approved_Conversion"] / df["Clicks"],
    np.nan
)

# CPA：单次获批转化成本
df["CPA"] = np.where(
    df["Approved_Conversion"] > 0,
    df["Spent"] / df["Approved_Conversion"],
    np.nan
)

# =====================================
# 3. 格式化百分比
# =====================================

df["CTR_pct"] = df["CTR"] * 100
df["CVR_pct"] = df["CVR"] * 100

# =====================================
# 4. 查看整体广告表现
# =====================================

total_impressions = df["Impressions"].sum()
total_clicks = df["Clicks"].sum()
total_spent = df["Spent"].sum()
total_approved = df["Approved_Conversion"].sum()

overall_ctr = total_clicks / total_impressions * 100

overall_cpc = (
    total_spent / total_clicks
    if total_clicks > 0 else np.nan
)

overall_cpa = (
    total_spent / total_approved
    if total_approved > 0 else np.nan
)

overall_cpm = total_spent / total_impressions * 1000

overall_cvr = (
    total_approved / total_clicks * 100
    if total_clicks > 0 else np.nan
)

print("=" * 50)
print("整体广告投放表现")
print("=" * 50)

print(f"总曝光量：{total_impressions:,}")
print(f"总点击量：{total_clicks:,}")
print(f"总广告花费：{total_spent:.2f}")
print(f"总获批转化量：{total_approved:,}")

print(f"整体 CTR：{overall_ctr:.2f}%")
print(f"整体 CPC：{overall_cpc:.2f}")
print(f"整体 CPM：{overall_cpm:.2f}")
print(f"整体 CVR：{overall_cvr:.2f}%")
print(f"整体 CPA：{overall_cpa:.2f}")

# =====================================
# 5. 保存结果
# =====================================

df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n广告指标计算完成！")
print("结果保存位置：", OUTPUT_PATH)
