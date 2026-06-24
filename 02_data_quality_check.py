import pandas as pd
from data_profiling import ProfileReport
import json
import os
from datetime import datetime

if __name__ == "__main__":
    clean_df = pd.read_csv("clean_data/clean_data.csv", encoding="utf-8")

    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    profile = ProfileReport(
        clean_df,
        title="电商零售数据集-清洗后数据质量报告",
        correlations={
            "pearson": {"calculate": True},
            "spearman": {"calculate": False},
            "kendall": {"calculate": False}
        },
        minimal=False
    )

    # 导出HTML可视化报告 + JSON结构化指标文件
    html_file = "output/数据质量报告.html"
    json_file = "output/数据质量指标.json"
    profile.to_file(html_file)
    with open(json_file, 'w', encoding="utf-8") as f:
        json.dump(profile.to_json(), f, indent=2, ensure_ascii=False)

    # 输出数据质量告警信息
    desc_info = profile.get_description()
    alert_list = desc_info.alerts
    print(f"\n===== 数据质量校验结果 =====")
    print(f"检测到数据质量告警总数：{len(alert_list)}")
    for alert in alert_list[:3]:
        print(f"- {alert}")

    # 统计核心业务指标
    valid_data = clean_df.dropna(subset=["Quantity", "UnitPrice"])
    total_sales = (valid_data['Quantity'] * valid_data['UnitPrice']).sum()
    return_rate = clean_df['is_return'].mean() * 100
    unique_customer = clean_df['CustomerID'].nunique()

    print(f"\n===== 核心业务指标概览 =====")
    print(f"总销售净额：{total_sales:,.2f}")
    print(f"退货订单占比：{return_rate:.2f}%")
    print(f"独立客户数量：{unique_customer:,}")

    print(f"\nHTML报告路径：{html_file}")
    print(f"JSON指标文件路径：{json_file}")