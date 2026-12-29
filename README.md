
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

- 女性广告记录的平均点击率高于男性广告记录。
- 不同年龄组广告记录的点击率分布存在统计学显著差异。
- 30-34 岁组的平均点击率低于其他年龄组。
- 40-44 岁和45-49岁组之间未发现统计学显著差异。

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

## 11. 运行环境

建议使用 Python 3.10 或更高版本。

安装依赖：

```bash
pip install -r requirements.txt
```

运行示例：

```bash
python src/01_data_inspection.py
python src/02_data_cleaning.py
python src/03_kpi_analysis.py
```
## 数据准备

本项目使用 Facebook 广告转化数据集 `KAG_conversion_data.csv`。

由于数据文件未包含在 GitHub 仓库中，运行项目前需要自行准备数据，并将 CSV 文件放置于以下目录：

```text
data/
└── raw/
    └── KAG_conversion_data.csv
```

## 运行步骤

请先安装项目依赖：

```bash
pip install -r requirements.txt
```

然后按照以下顺序运行分析脚本：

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

运行完成后，清洗后的数据和分析结果将保存至 `data/processed/`，可视化图表将保存至 `outputs/figures/`。