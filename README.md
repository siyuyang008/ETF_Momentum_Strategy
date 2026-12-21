# ETF Momentum Strategy
**A Python-based ETF Momentum and Volatility Rotation Research Project**

## 1. Project Overview
本项目使用 Python 对 A 股 ETF 进行量化研究，尝试结合动量因子与波动率因子，构建 ETF 轮动策略，并探索其历史表现。

主要研究问题：
- 不同 ETF 的中短期动量表现是否存在差异？
- 波动率指标能否辅助识别风险？
- 能否通过因子评分构建 ETF 轮动框架？

## 2. ETF Research Universe
研究池包含 8 只 ETF：
- 沪深300ETF（510300）
- 中证500ETF（510500）
- 中证1000ETF（512100）
- 创业板ETF（159915）
- 科创50ETF（588000）
- 证券ETF（512880）
- 医药ETF（512010）
- 黄金ETF（518880）

## 3. Data and Tools
**Data source:** 新浪财经历史 ETF 行情，通过 AKShare 获取。

**Main tools:**
- Python 3.12
- Pandas、NumPy
- Matplotlib、SciPy
- Scikit-learn、AKShare

数据处理包括行情获取、缺失值检查、重复日期检查和基础清洗。

## 4. Factor Construction
计算以下指标：
- 20-day momentum
- 60-day momentum
- 20-day annualized volatility

综合评分采用每日截面排名：
- 20-day momentum rank：40%
- 60-day momentum rank：40%
- Low-volatility rank：20%

根据综合评分探索 ETF 轮动选择方法。

## 5. Project Structure
```text
ETF_Momentum_Strategy/
├── src/
│   ├── backtest.py
│   ├── data_check.py
│   ├── data_clean.py
│   ├── data_loader.py
│   ├── factor_calculation.py
│   └── portfolio.py
├── results/
│   ├── figures/
│   │   └── nav_comparison.png
│   └── tables/
│       └── strategy_returns.csv
├── main.py
└── test_environment.py
```

## 6. Current Progress
已完成：
- ETF 历史行情获取
- 数据质量检查与清洗
- 动量及波动率因子计算
- 综合因子评分
- 初步回测程序
- 净值图和结果表格输出

## 7. Limitations and Future Improvements
当前版本属于初步研究原型，现有回测结果尚不能作为有效的月度持有策略业绩。

后续改进方向：
1. 修正月度调仓后的完整持有期收益计算。
2. 统一策略与基准的收益日期。
3. 完善交易成本和风险指标计算。
4. 研究 ETF 复权价格及分红处理。
5. 增加样本外测试和稳健性分析。

## 8. Author's Contribution
本人主要负责项目设计、数据获取与清洗、因子计算、策略框架实现及初步回测分析，并通过检查代码逻辑识别出需要进一步修正的回测问题。

**Disclaimer:** This project is for quantitative research and educational purposes only. It does not constitute investment advice.
