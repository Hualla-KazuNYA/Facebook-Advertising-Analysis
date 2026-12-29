
import pandas as pd
from pathlib import Path

# 1. 获取项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. 读取广告数据
DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "KAG_conversion_data.csv"
)

df = pd.read_csv(DATA_PATH)

# 3. 查看数据规模
print("=" * 50)
print("一、数据规模")
print("=" * 50)

print("数据行数和列数：", df.shape)

# 4. 查看前五行
print("\n二、数据预览")
print(df.head())

# 5. 查看字段类型
print("\n三、字段信息")
df.info()

# 6. 查看统计描述
print("\n四、描述性统计")
print(df.describe())

# 7. 检查缺失值
print("\n五、缺失值检查")
print(df.isnull().sum())

# 8. 检查重复值
print("\n六、重复值检查")
print("重复记录数量：", df.duplicated().sum())

# 9. 检查广告计划数量
print("\n七、广告计划分布")
print(df["xyz_campaign_id"].value_counts())

# 10. 检查年龄和性别分布
print("\n八、用户群体分布")
print("年龄分布：")
print(df["age"].value_counts())

print("\n性别分布：")
print(df["gender"].value_counts())

print("\n数据初步检查完成！")
