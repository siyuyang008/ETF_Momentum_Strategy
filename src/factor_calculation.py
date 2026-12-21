
import os
import pandas as pd
import numpy as np

DATA_DIR = "data/processed"
OUTPUT_DIR = "data/processed"

ETF_FILES = [
    "sh510300.csv",
    "sh510500.csv",
    "sh512100.csv",
    "sz159915.csv",
    "sh588000.csv",
    "sh512880.csv",
    "sh512010.csv",
    "sh518880.csv",
]


def calculate_factors():
    all_data = []

    for file in ETF_FILES:
        code = file.replace(".csv", "")
        path = os.path.join(DATA_DIR, file)

        df = pd.read_csv(path)
        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date")

        df["return"] = df["close"].pct_change()
        df["momentum_20"] = df["close"].pct_change(20)
        df["momentum_60"] = df["close"].pct_change(60)
        df["volatility_20"] = (
            df["return"].rolling(20).std() * np.sqrt(252)
        )

        df["code"] = code
        all_data.append(df)

    data = pd.concat(all_data, ignore_index=True)

    # 每个交易日进行截面排名
    data["momentum_rank"] = data.groupby("date")[
        "momentum_20"
    ].rank(pct=True)

    data["momentum_60_rank"] = data.groupby("date")[
        "momentum_60"
    ].rank(pct=True)

    data["volatility_rank"] = data.groupby("date")[
        "volatility_20"
    ].rank(pct=True, ascending=True)

    data["score"] = (
        0.4 * data["momentum_rank"]
        + 0.4 * data["momentum_60_rank"]
        + 0.2 * data["volatility_rank"]
    )

    output_path = os.path.join(
        OUTPUT_DIR, "factor_data.csv"
    )

    data.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("因子计算完成！")
    print("数据行数：", len(data))
    print(data[[
        "date", "code", "momentum_20",
        "momentum_60", "volatility_20", "score"
    ]].tail(10))


if __name__ == "__main__":
    calculate_factors()
