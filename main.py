
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

PATH = "results/tables/strategy_returns.csv"

df = pd.read_csv(PATH)
df["date"] = pd.to_datetime(df["date"])

returns = df["return"].dropna()
nav = (1 + returns).cumprod()

# 绩效指标
total_return = nav.iloc[-1] - 1
annual_return = nav.iloc[-1] ** (12 / len(returns)) - 1
annual_volatility = returns.std() * np.sqrt(12)
sharpe = annual_return / annual_volatility if annual_volatility > 0 else np.nan

drawdown = nav / nav.cummax() - 1
max_drawdown = drawdown.min()

win_rate = (returns > 0).mean()
avg_monthly_return = returns.mean()

print("=" * 45)
print("ETF 双因子轮动策略绩效报告")
print("=" * 45)

print(f"累计收益率：{total_return:.2%}")
print(f"年化收益率：{annual_return:.2%}")
print(f"年化波动率：{annual_volatility:.2%}")
print(f"最大回撤：{max_drawdown:.2%}")
print(f"夏普比率：{sharpe:.2f}")
print(f"月度胜率：{win_rate:.2%}")
print(f"平均月收益率：{avg_monthly_return:.2%}")

print("\n报告生成完成！")
