
import os
import time
import akshare as ak
import pandas as pd
from tqdm import tqdm

ETF_POOL = {
    "sh510300": "沪深300ETF",
    "sh510500": "中证500ETF",
    "sh512100": "中证1000ETF",
    "sz159915": "创业板ETF",
    "sh588000": "科创50ETF",
    "sh512880": "证券ETF",
    "sh512010": "医药ETF",
    "sh518880": "黄金ETF",
}

OUTPUT_DIR = "data/raw"


def download_one(symbol, name):
    try:
        df = ak.fund_etf_hist_sina(symbol=symbol)

        if df.empty:
            print(f"{symbol} {name}：没有数据")
            return False

        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date")
        df = df.drop_duplicates(subset=["date"])

        # 统一保存为CSV
        path = os.path.join(OUTPUT_DIR, f"{symbol}.csv")
        df.to_csv(path, index=False, encoding="utf-8-sig")

        print(f"{symbol} {name}：成功，{len(df)}条记录")
        return True

    except Exception as e:
        print(f"{symbol} {name}：下载失败：{e}")
        return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    success = 0

    for symbol, name in tqdm(ETF_POOL.items(), desc="下载ETF"):
        if download_one(symbol, name):
            success += 1

        time.sleep(3)

    print(f"\n下载结束：成功 {success}/{len(ETF_POOL)} 只")


if __name__ == "__main__":
    main()
