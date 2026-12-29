
import pandas as pd
from pathlib import Path

# =====================================
# 1. 设置文件路径
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "KAG_conversion_data.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "advertising_cleaned.csv"
)

# =====================================
# 2. 读取原始数据
# =====================================

df = pd.read_csv(INPUT_PATH)

print("原始数据规模：", df.shape)

# 保留原始数据，不直接修改源文件
df_clean = df.copy()

# =====================================
# 3. 检查缺失值
# =====================================

print("\n===== 缺失值检查 =====")

missing_values = df_clean.isnull().sum()

print(missing_values)

print(
    "缺失值总数：",
    missing_values.sum()
)

# =====================================
# 4. 检查重复值
# =====================================

print("\n===== 重复值检查 =====")

duplicate_count = df_clean.duplicated().sum()

print("重复记录数量：", duplicate_count)

df_clean = df_clean.drop_duplicates()

# =====================================
# 5. 检查异常业务数据
# =====================================

print("\n===== 业务规则检查 =====")

invalid_checks = {
    "负数曝光量": df_clean["Impressions"] < 0,
    "负数点击量": df_clean["Clicks"] < 0,
    "点击量超过曝光量": (
        df_clean["Clicks"] > df_clean["Impressions"]
    ),
    "负数广告花费": df_clean["Spent"] < 0,
    "负数总转化量": df_clean["Total_Conversion"] < 0,
    "负数获批转化量": (
        df_clean["Approved_Conversion"] < 0
    ),
    "获批转化量超过总转化量": (
        df_clean["Approved_Conversion"]
        > df_clean["Total_Conversion"]
    )
}

for check_name, condition in invalid_checks.items():
    print(
        f"{check_name}：{condition.sum()} 条"
    )

# 检查数据是否符合业务规则
invalid_mask = pd.Series(
    False,
    index=df_clean.index
)

for condition in invalid_checks.values():
    invalid_mask |= condition

print(
    "\n违反业务规则的记录数：",
    invalid_mask.sum()
)

# 不擅自删除异常记录，先输出检查结果
if invalid_mask.any():
    print("发现异常记录，需要进一步核查。")
else:
    print("业务规则检查通过。")

# =====================================
# 6. 检查关键字段类型
# =====================================

print("\n===== 字段类型检查 =====")

print(df_clean.dtypes)

# =====================================
# 7. 保存清洗后的数据
# =====================================

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df_clean.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# 8. 输出最终结果
# =====================================

print("\n===== 数据清洗完成 =====")

print("清洗前记录数：", len(df))

print("清洗后记录数：", len(df_clean))

print("最终数据保存位置：", OUTPUT_PATH)