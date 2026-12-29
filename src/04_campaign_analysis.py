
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
# 2. 按广告计划分组
# =====================================

campaign_analysis = df.groupby(
    "xyz_campaign_id"
).agg(
    impressions=("Impressions", "sum"),
    clicks=("Clicks", "sum"),
    spend=("Spent", "sum"),
    total_conversion=("Total_Conversion", "sum"),
    approved_conversion=("Approved_Conversion", "sum"),
    ad_count=("ad_id", "nunique")
).reset_index()

# =====================================
# 3. 计算广告核心指标
# =====================================

campaign_analysis["CTR"] = (
    campaign_analysis["clicks"]
    / campaign_analysis["impressions"]
    * 100
)

campaign_analysis["CPC"] = np.where(
    campaign_analysis["clicks"] > 0,
    campaign_analysis["spend"]
    / campaign_analysis["clicks"],
    np.nan
)

campaign_analysis["CVR"] = np.where(
    campaign_analysis["clicks"] > 0,
    campaign_analysis["approved_conversion"]
    / campaign_analysis["clicks"]
    * 100,
    np.nan
)

campaign_analysis["CPA"] = np.where(
    campaign_analysis["approved_conversion"] > 0,
    campaign_analysis["spend"]
    / campaign_analysis["approved_conversion"],
    np.nan
)

# =====================================
# 4. 输出分析结果
# =====================================

print("=" * 60)
print("广告计划效果对比分析")
print("=" * 60)

print(
    campaign_analysis.round(2).to_string(index=False)
)

# =====================================
# 5. 找出表现最好的广告计划
# =====================================

best_ctr = campaign_analysis.loc[
    campaign_analysis["CTR"].idxmax()
]

best_cpa = campaign_analysis.loc[
    campaign_analysis["CPA"].idxmin()
]

print("\n===== 分析结论 =====")

print(
    "点击率最高的广告计划：",
    best_ctr["xyz_campaign_id"]
)

print(
    "获批转化成本最低的广告计划：",
    best_cpa["xyz_campaign_id"]
)

# =====================================
# 6. 保存结果
# =====================================

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "campaign_analysis.csv"
)

campaign_analysis.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n广告计划分析结果已保存!")
