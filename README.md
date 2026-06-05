[README.md](https://github.com/user-attachments/files/28637240/README.md)
# 基于Python的美股七巨头投资组合分析

## 项目简介
本项目利用Python对美股“七巨头”（AAPL, MSFT, GOOGL, AMZN, NVDA, META, TSLA）过去五年的历史数据进行分析。通过计算年化收益率、波动率和夏普比率等核心指标，以及进行10000次蒙特卡洛模拟，探索最优的资产配置方案。

## 数据来源
- 数据来源：Yahoo Finance，通过 `akshare` 库获取
- 分析周期：2019年1月1日 至 2024年1月1日

## 核心工具
- Python（Pandas, NumPy, Matplotlib）
- Jupyter Notebook
- akshare

## 核心指标
- 年化收益率
- 年化波动率
- 夏普比率

## 分析成果
### 1. 七巨头股价走势对比
![股价走势图](price_chart.png)

### 2. 投资组合有效边界（蒙特卡洛模拟）
![有效边界](efficient_frontier.png)

## 项目结论
通过10000次蒙特卡洛模拟，我们找到了一个最优投资组合，其夏普比率达到最高，意味着每承担一单位风险，能获得最高的超额回报。这验证了投资组合理论在分散风险方面的有效性。

## 如何运行
1. 克隆本仓库到本地
2. 安装依赖：`pip install akshare pandas numpy matplotlib jupyter`
3. 用 Jupyter Notebook 打开 `portfolio_analysis.ipynb`
4. 依次运行所有代码块

## 作者
胡续智 - 西安财经大学 投资学专业
