
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "data/processed/factor_data.csv"
RESULT_DIR = "results"
FIGURE_DIR = "results/figures"
TABLE_DIR = "results/tables"

os.makedirs(FIGURE_DIR, exist_ok=True)
os.makedirs(TABLE_DIR, exist_ok=True)

TOP_N = 2
COST = 0.001


def run_backtest():
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["code", "date"])

    # 每只ETF的下一交易日收益
    df["next_return"] = (
        df.groupby("code")["close"].shift(-1)
        / df["close"] - 1
    )

    # 每月最后一个交易日
    df["month"] = df["date"].dt.to_period("M")
    rebalance_dates = (
        df.groupby("month")["date"].max().sort_values().tolist()
    )

    holdings = {}
    results = []

    for date in rebalance_dates:
        today = df[df["date"] == date].copy()

        # 只使用当天收盘时已经知道的因子
        today = today.dropna(
            subset=["score", "next_return"]
        )

        selected = (
            today.sort_values("score", ascending=False)
            .head(TOP_N)["code"].tolist()
        )

        if not selected:
            continue

        new_holdings = set(selected)
        old_holdings = set(holdings.get("codes", []))

        # 简单换手率：新增和卖出权重的总和
        turnover = len(new_holdings.symmetric_difference(
            old_holdings
        )) / (2 * TOP_N)

        period_data = df[
            (df["date"] == date)
            & (df["code"].isin(selected))
        ]

        gross_return = period_data["next_return"].mean()
        net_return = gross_return - turnover * COST

        results.append({
            "date": date,
            "return": net_return,
            "gross_return": gross_return,
            "turnover": turnover,
            "holdings": ",".join(selected),
        })

        holdings["codes"] = selected

    result = pd.DataFrame(results).sort_values("date")
    result["nav"] = (1 + result["return"]).cumprod()

    result.to_csv(
        f"{TABLE_DIR}/strategy_returns.csv",
        index=False,
        encoding="utf-8-sig",
    )

    # 基准：510300，同样采用每月首个持有日的下一交易日收益
    benchmark = df[df["code"] == "sh510300"][
        ["date", "next_return"]
    ].copy()

    result = result.merge(
        benchmark,
        on="date",
        how="left",
    )

    result["benchmark_nav"] = (
        1 + result["next_return"]
    ).cumprod()

    # 绩效指标
    daily_returns = result["return"].dropna()
    annual_return = (
        result["nav"].iloc[-1] ** (12 / len(result)) - 1
    )
    annual_volatility = daily_returns.std() * np.sqrt(12)
    sharpe = (
        annual_return / annual_volatility
        if annual_volatility > 0 else np.nan
    )

    drawdown = result["nav"] / result["nav"].cummax() - 1
    max_drawdown = drawdown.min()

    print("\n========== 回测结果 ==========")
    print(f"年化收益率：{annual_return:.2%}")
    print(f"年化波动率：{annual_volatility:.2%}")
    print(f"最大回撤：{max_drawdown:.2%}")
    print(f"夏普比率（简化）：{sharpe:.2f}")
    print(f"累计收益率：{result['nav'].iloc[-1] - 1:.2%}")

    # 净值曲线
    plt.figure(figsize=(12, 6))
    plt.plot(result["date"], result["nav"], label="Dual Factor Strategy")
    plt.plot(result["date"], result["benchmark_nav"], label="510300 Benchmark")
    plt.title("ETF Dual-Factor Rotation Backtest")
    plt.xlabel("Date")
    plt.ylabel("Net Asset Value")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(
        f"{FIGURE_DIR}/nav_comparison.png",
        dpi=200,
    )
    plt.close()

    print("\n净值图已保存：results/figures/nav_comparison.png")
    print("回测数据已保存：results/tables/strategy_returns.csv")


if __name__ == "__main__":
    run_backtest()
