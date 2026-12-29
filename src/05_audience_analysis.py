
import pandas as pd
import numpy as np
from pathlib import Path

# =====================================
# 1. 读取数据
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_with_kpis.csv"
)

df = pd.read_csv(DATA_PATH)

# =====================================
# 2. 年龄段分析
# =====================================

age_analysis = df.groupby("age").agg(
    impressions=("Impressions", "sum"),
    clicks=("Clicks", "sum"),
    spend=("Spent", "sum"),
    conversions=("Total_Conversion", "sum"),
    approved_conversion=("Approved_Conversion", "sum"),
    ad_count=("ad_id", "nunique")
).reset_index()

# 计算核心指标

age_analysis["CTR"] = (
    age_analysis["clicks"]
    / age_analysis["impressions"]
    * 100
)

age_analysis["CPC"] = np.where(
    age_analysis["clicks"] > 0,
    age_analysis["spend"]
    / age_analysis["clicks"],
    np.nan
)

age_analysis["CVR"] = np.where(
    age_analysis["clicks"] > 0,
    age_analysis["approved_conversion"]
    / age_analysis["clicks"]
    * 100,
    np.nan
)

age_analysis["CPA"] = np.where(
    age_analysis["approved_conversion"] > 0,
    age_analysis["spend"]
    / age_analysis["approved_conversion"],
    np.nan
)

print("=" * 50)
print("不同年龄段广告效果分析")
print("=" * 50)

print(age_analysis.round(2).to_string(index=False))

# =====================================
# 3. 性别分析
# =====================================

gender_analysis = df.groupby("gender").agg(
    impressions=("Impressions", "sum"),
    clicks=("Clicks", "sum"),
    spend=("Spent", "sum"),
    conversions=("Total_Conversion", "sum"),
    approved_conversion=("Approved_Conversion", "sum"),
    ad_count=("ad_id", "nunique")
).reset_index()

gender_analysis["CTR"] = (
    gender_analysis["clicks"]
    / gender_analysis["impressions"]
    * 100
)

gender_analysis["CPC"] = np.where(
    gender_analysis["clicks"] > 0,
    gender_analysis["spend"]
    / gender_analysis["clicks"],
    np.nan
)

gender_analysis["CVR"] = np.where(
    gender_analysis["clicks"] > 0,
    gender_analysis["approved_conversion"]
    / gender_analysis["clicks"]
    * 100,
    np.nan
)

gender_analysis["CPA"] = np.where(
    gender_analysis["approved_conversion"] > 0,
    gender_analysis["spend"]
    / gender_analysis["approved_conversion"],
    np.nan
)

print("\n" + "=" * 50)
print("不同性别广告效果分析")
print("=" * 50)

print(gender_analysis.round(2).to_string(index=False))

# =====================================
# 4. 保存分析结果
# =====================================

age_analysis.to_csv(
    PROJECT_ROOT / "data" / "processed" / "age_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

gender_analysis.to_csv(
    PROJECT_ROOT / "data" / "processed" / "gender_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n用户群体分析完成！")
