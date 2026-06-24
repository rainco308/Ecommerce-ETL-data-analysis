import pandas as pd
import numpy as np
import os

def clean_ecommerce(df):
    df = df.copy()
    df['is_return'] = (df['Quantity'] < 0) | (df['UnitPrice'] < 0)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')
    df['CustomerID'] = pd.to_numeric(df['CustomerID'], errors='coerce')
    df['Country'] = df['Country'].astype(str).str.strip()

    # 极端异常值盖帽处理，赋值为空方便后续追溯，不直接删除数据
    df.loc[df['Quantity'].abs() > 10000, 'Quantity'] = np.nan
    df.loc[(df['UnitPrice'] <= 0) | (df['UnitPrice'] > 1000), 'UnitPrice'] = np.nan

    before = len(df)
    df.drop_duplicates(inplace=True)
    print(f"数据去重：共删除 {before - len(df)} 条重复数据")

    return df

if __name__ == "__main__":
    raw_path = "raw_data/E_Commerce_Data.csv"
    df = pd.read_csv(raw_path, encoding='latin1')
    print(f"原始数据集：{df.shape[0]} 行，{df.shape[1]} 列")

    # 执行精细化清洗
    df_clean = clean_ecommerce(df)
    print(f"清洗后数据集：{df_clean.shape[0]} 行，{df_clean.shape[1]} 列")

    # 保存清洗后数据集，给下游质量校验、业务分析使用
    os.makedirs("clean_data", exist_ok=True)
    save_path = "clean_data/clean_data.csv"
    df_clean.to_csv(save_path, index=False, encoding="utf-8")
    print(f"清洗完成，数据已保存至：{save_path}")