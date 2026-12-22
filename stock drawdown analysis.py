
import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt

# 1. 获取宁德时代最近一年日线数据
df = ak.stock_zh_a_hist_sina(
    symbol="sz300750",
    period="daily",
    start_date="20251222",
    end_date="20261222",
    adjust="qfq"
)

# 2. 数据清洗
df["date"] = pd.to_datetime(df["date"])
df["close"] = pd.to_numeric(df["close"], errors="coerce")
df = df[["date", "close"]].dropna()
df = df.drop_duplicates("date").sort_values("date")

# 3. 数据检查
print("数据条数：", len(df))
print("开始日期：", df["date"].min())
print("结束日期：", df["date"].max())
print("缺失值：", df.isnull().sum().sum())
print("重复日期：", df["date"].duplicated().sum())

# 4. 最大回撤
df["peak"] = df["close"].cummax()
df["drawdown"] = df["close"] / df["peak"] - 1
mdd = df["drawdown"].min()
trough_idx = df["drawdown"].idxmin()
peak_idx = df.loc[:trough_idx, "close"].idxmax()

print("回撤高点日期：", df.loc[peak_idx, "date"])
print("回撤高点价格：", df.loc[peak_idx, "close"])
print("回撤低点日期：", df.loc[trough_idx, "date"])
print("回撤低点价格：", df.loc[trough_idx, "close"])
print(f"最大回撤：{mdd:.2%}")

# 5. 绘制股价走势图
plt.figure(figsize=(12, 6))
plt.plot(df["date"], df["close"])
plt.title("CATL (300750) Daily Closing Price - One Year")
plt.xlabel("Date")
plt.ylabel("Adjusted Closing Price (CNY)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("results/figures/300750_price.png", dpi=300)
plt.show()

# 6. 保存数据
df.to_csv(
    "results/tables/300750_daily_data.csv",
    index=False,
    encoding="utf-8-sig"
)

print("分析完成！")
