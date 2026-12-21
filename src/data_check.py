
import os
import pandas as pd

DATA_DIR = "data/raw"

files = sorted(
    f for f in os.listdir(DATA_DIR)
    if f.endswith(".csv")
)

print("=" * 65)
print("ETF 数据质量检查")
print("=" * 65)

for file in files:
    path = os.path.join(DATA_DIR, file)
    df = pd.read_csv(path)

    df["date"] = pd.to_datetime(df["date"])

    print(f"\n文件：{file}")
    print(f"数据行数：{len(df)}")
    print(f"起始日期：{df['date'].min().date()}")
    print(f"结束日期：{df['date'].max().date()}")
    print(f"重复日期：{df['date'].duplicated().sum()}")
    print(f"缺失值总数：{df.isnull().sum().sum()}")
    print(f"收盘价异常值：{(df['close'] <= 0).sum()}")

    print("\n各字段缺失值数量：")
    print(df.isnull().sum().to_string())

print("\n检查完成！")
