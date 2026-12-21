
import os
import pandas as pd

RAW_DIR = "data/raw"
CLEAN_DIR = "data/processed"

os.makedirs(CLEAN_DIR, exist_ok=True)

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

KEEP_COLUMNS = [
    "date",
    "open",
    "high",
    "low",
    "close",
    "volume",
    "amount",
]


def clean_data():
    for file in ETF_FILES:
        raw_path = os.path.join(RAW_DIR, file)

        if not os.path.exists(raw_path):
            print(f"文件不存在：{file}")
            continue

        df = pd.read_csv(raw_path)

        df = df[KEEP_COLUMNS].copy()

        df["date"] = pd.to_datetime(df["date"])

        numeric_columns = KEEP_COLUMNS[1:]
        for col in numeric_columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df = df.dropna(subset=["date", "close"])

        df = df.sort_values("date")
        df = df.drop_duplicates(subset=["date"])

        df = df[df["close"] > 0]

        output_path = os.path.join(
            CLEAN_DIR, file
        )

        df.to_csv(
            output_path,
            index=False,
            encoding="utf-8-sig"
        )

        print(
            f"{file} 清洗完成："
            f"{len(df)}条记录"
        )


if __name__ == "__main__":
    clean_data()
