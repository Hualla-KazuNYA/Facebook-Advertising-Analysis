
# Facebook Advertising Performance Analysis

## 1. 项目简介

本项目基于 Facebook 广告投放数据集，使用 Python 对广告投放效果和用户群体表现进行分析。

通过数据清洗、广告指标计算、广告计划分析、用户群体分析和统计学检验，探索不同广告计划及用户群体之间的广告表现差异，为广告投放优化提供数据参考。

## 2. 项目目标

- 分析不同广告计划的投放效果。
- 计算 CTR、CPC、CPM、CVR 和 CPA 等核心广告指标。
- 分析不同年龄、性别群体的广告表现。
- 使用统计学检验探索不同群体之间的点击率差异。
- 根据分析结果提出广告投放优化建议。

## 3. 技术栈

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Git / GitHub

## 4. 数据集说明

数据文件：KAG_conversion_data.csv

数据包含 Facebook 广告投放记录，主要字段包括：

| 字段 | 含义 |
|---|---|
| ad_id | 广告记录 ID |
| xyz_campaign_id | 广告计划 ID |
| fb_campaign_id | Facebook 广告计划 ID |
| age | 目标年龄组 |
| gender | 目标性别 |
| interest | 兴趣类别 |
| Impressions | 广告曝光量 |
| Clicks | 广告点击量 |
| Spent | 广告花费 |
| Total_Conversion | 总转化量 |
| Approved_Conversion | 已批准转化量 |

### 数据集基本情况

| 项目 | 结果 |
|---|---:|
| 数据记录数 | 1,143 |
| 字段数量 | 11 |
| 广告计划数量 | 3 |
| 缺失值数量 | 0 |
| 完全重复记录数 | 0 |

数据检查结果显示，原始数据不存在缺失值和完全重复记录，为后续数据清洗、指标计算及统计分析提供了基础。

## 5. 核心分析指标

| 指标 | 计算方式 |
|---|---|
| CTR | Clicks / Impressions |
| CPC | Spent / Clicks |
| CPM | Spent / Impressions × 1000 |
| CVR | Approved_Conversion / Clicks |
| CPA | Spent / Approved_Conversion |

## 6. 分析内容

### 6.1 数据清洗

- 检查缺失值和重复记录。
- 检查广告指标中的异常业务规则。
- 保存清洗后的数据。

### 6.2 广告计划分析

- 对不同广告计划的曝光、点击、花费和转化进行汇总。
- 比较不同广告计划的 CTR、CPC、CVR 和 CPA。

### 6.3 用户群体分析

- 分析不同年龄群体的广告表现。
- 分析不同性别群体的广告表现。
- 比较不同群体的点击率和转化表现。

### 6.4 统计学检验

- 使用 Mann-Whitney U 检验比较不同性别广告记录的点击率分布。
- 使用 Kruskal-Wallis H 检验比较不同年龄组的点击率分布。
- 使用 Holm 方法进行年龄组两两比较的多重检验校正。

## 7. 数据可视化

### 不同广告计划的点击率

![Campaign CTR](outputs/figures/campaign_ctr.png)

### 不同广告计划的获客成本

![Campaign CPA](outputs/figures/campaign_cpa.png)

### 不同年龄群体的转化率

![Age CVR](outputs/figures/age_cvr.png)

### 不同性别群体的转化率

![Gender CVR](outputs/figures/gender_cvr.png)


## 8. 当前分析发现

### 8.1 性别群体分析

- 女性广告记录的平均 CTR 为 0.0194%，男性广告记录为 0.0137%。
- Mann-Whitney U 检验显示，两组广告记录的 CTR 分布存在统计学显著差异。
- 该结果反映的是当前数据集中的观察性差异，不能据此推断性别对 CTR 具有因果影响。

### 8.2 年龄群体分析

- Kruskal-Wallis H 检验显示，不同年龄组广告记录的 CTR 分布存在统计学显著差异。
- 30-34 岁组的平均 CTR 最低。
- 经 Holm 多重检验校正后，40-44 岁组与45-49 岁组之间未发现统计学显著差异，其余年龄组两两比较均达到统计学显著水平。

### 8.3 业务启示

- 评估目标受众时，应结合 CTR、CVR、CPA 和转化量等指标，而不是仅根据点击率判断投放效果。
- 可以进一步关注不同年龄及性别群体的转化成本表现，为后续受众细分分析提供参考。
- 当前分析属于历史广告数据的观察性分析，实际投放策略仍需结合更多数据及后续投放实验验证。

## 9. 项目局限性

- 数据不包含日期字段，无法进行时间趋势分析。
- 数据不包含销售收入，无法计算 ROAS。
- 广告记录并非随机实验样本，统计检验结果不能直接解释为因果关系。
- 不同广告记录可能存在相关性，统计显著性需要谨慎解释。

## 10. 项目结构

```text
Advertising_Analysis/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── outputs/
│   └── figures/
├── requirements.txt
├── .gitignore
└── README.md
```

## 11. 环境配置与项目运行

### 11.1 运行环境

- Python 3.10 或更高版本
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels

### 11.2 数据准备

本项目使用 Facebook 广告转化数据集 `KAG_conversion_data.csv`。

由于原始数据文件未上传至 GitHub，运行项目前需要自行准备数据，并放置于以下目录：

```text
data/
└── raw/
    └── KAG_conversion_data.csv
```

### 11.3 安装依赖

在项目根目录执行：

```bash
pip install -r requirements.txt
```

### 11.4 运行分析脚本

请按照以下顺序执行：

```bash
python src/01_data_inspection.py
python src/02_data_cleaning.py
python src/03_kpi_analysis.py
python src/04_campaign_analysis.py
python src/05_audience_analysis.py
python src/06_visualization.py
python src/07_statistical_analysis.py
python src/08_age_statistical_analysis.py
python src/09_age_pairwise_analysis.py
```

### 11.5 输出文件

运行完成后：

- 清洗后的数据及分析结果保存在 `data/processed/`。
- 数据可视化图表保存在 `outputs/figures/`。
