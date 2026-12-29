
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================
# 1. 设置路径
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_with_kpis.csv"
)

FIGURE_PATH = PROJECT_ROOT / "outputs" / "figures"

FIGURE_PATH.mkdir(
    parents=True,
    exist_ok=True
)

df = pd.read_csv(DATA_PATH)

# 设置绘图风格
sns.set_theme(style="whitegrid")

# =====================================
# 2. 广告计划分析
# =====================================

campaign = df.groupby("xyz_campaign_id").agg(
    impressions=("Impressions", "sum"),
    clicks=("Clicks", "sum"),
    spend=("Spent", "sum"),
    conversions=("Approved_Conversion", "sum")
).reset_index()

campaign["CTR"] = (
    campaign["clicks"]
    / campaign["impressions"]
    * 100
)

campaign["CPA"] = (
    campaign["spend"]
    / campaign["conversions"].replace(0, float("nan"))
)

# =====================================
# 图1：广告计划点击率对比
# =====================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=campaign,
    x="xyz_campaign_id",
    y="CTR"
)

plt.title("CTR Comparison by Campaign")
plt.xlabel("Campaign ID")
plt.ylabel("CTR (%)")

plt.tight_layout()

plt.savefig(
    FIGURE_PATH / "campaign_ctr.png",
    dpi=300
)

plt.show()

# =====================================
# 图2：广告计划获批转化成本
# =====================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=campaign,
    x="xyz_campaign_id",
    y="CPA"
)

plt.title("CPA Comparison by Campaign")
plt.xlabel("Campaign ID")
plt.ylabel("CPA")

plt.tight_layout()

plt.savefig(
    FIGURE_PATH / "campaign_cpa.png",
    dpi=300
)

plt.show()

# =====================================
# 图3：不同年龄段的转化表现
# =====================================

age = df.groupby("age").agg(
    clicks=("Clicks", "sum"),
    conversions=("Approved_Conversion", "sum")
).reset_index()

age["CVR"] = (
    age["conversions"]
    / age["clicks"].replace(0, float("nan"))
    * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=age,
    x="age",
    y="CVR"
)

plt.title("Conversion Rate by Age")
plt.xlabel("Age Group")
plt.ylabel("CVR (%)")

plt.tight_layout()

plt.savefig(
    FIGURE_PATH / "age_cvr.png",
    dpi=300
)

plt.show()

# =====================================
# 图4：不同性别的广告表现
# =====================================

gender = df.groupby("gender").agg(
    clicks=("Clicks", "sum"),
    conversions=("Approved_Conversion", "sum")
).reset_index()

gender["CVR"] = (
    gender["conversions"]
    / gender["clicks"].replace(0, float("nan"))
    * 100
)

plt.figure(figsize=(7, 5))

sns.barplot(
    data=gender,
    x="gender",
    y="CVR"
)

plt.title("Conversion Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("CVR (%)")

plt.tight_layout()

plt.savefig(
    FIGURE_PATH / "gender_cvr.png",
    dpi=300
)

plt.show()

print("所有图表生成成功！")
print("图表保存位置：", FIGURE_PATH)
