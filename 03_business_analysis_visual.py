import pandas as pd
import matplotlib.pyplot as plt
import os

# 解决中文乱码
plt.rcParams["font.family"] = "SimHei"
plt.rcParams["axes.unicode_minus"] = False

if __name__ == "__main__":
    df = pd.read_csv("clean_data/clean_data.csv", encoding="utf-8")
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    os.makedirs("images", exist_ok=True)

    # 1.各国销售额TOP10
    country_sales = df.groupby("Country")["TotalPrice"].sum().sort_values(ascending=False).head(10)
    country_sales.plot(kind="bar", figsize=(10, 5), title="各国销售额TOP10",rot=0)
    plt.xlabel("国家")
    plt.ylabel("销售额")
    plt.tight_layout()
    plt.savefig("images/各国销售额TOP10.png")

    # 2.热销商品销量TOP10
    plt.clf()
    top_product = df.groupby("StockCode")["Quantity"].sum().sort_values(ascending=False).head(10)
    top_product.plot(kind="bar", figsize=(10, 5), title="热销商品销量TOP10",color="orange",rot=0)
    plt.xlabel("商品")
    plt.ylabel("销量")
    plt.tight_layout()
    plt.savefig("images/热销商品销量TOP10.png")

    # 3.月度销售趋势
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["month"] = df["InvoiceDate"].dt.to_period("M")
    month_sales = df.groupby("month")["TotalPrice"].sum()
    month_sales.plot(kind="line", marker="o", figsize=(10, 5), title="月度销售额趋势",color="purple",
                     linewidth=2,markersize=7)
    max_sales=month_sales.max()
    plt.ylim(0,max_sales*1.1)
    plt.xlabel("月份")
    plt.ylabel("销售额")
    plt.tight_layout()
    plt.savefig("images/月度销售额趋势.png")

    # 高价值客户TOP10统计
    top_customer = df.groupby("CustomerID")["TotalPrice"].sum().sort_values(ascending=False).head(10)
    print("高价值客户TOP10：")
    print(top_customer)