import pandas as pd
import matplotlib.pyplot as plt
import io

# Dữ liệu CSV từ tệp 1H25_financial_highlights.csv
csv_data = """
"Balance sheet (VND Bn)",2Q24,3Q24,4Q24,1Q25,2Q25,6M24,6M25,"6M25 vs 6M24","2Q25 vs 1Q25","2Q25 vs 2Q24"
"Total assets",908307,927053,978799,989216,1037645,908307,1037645,"14.2%","4.9%","14.2%"
"Deposits from customers",495977,514467,564536,569855,589078,495977,589078,"18.8%","3.4%","18.8%"
"Credit growth1","11.6%","17.4%","20.8%","3.8%","10.6%","11.6%","10.6%","-95 bps","+680 bps","-95 bps"
"CASA","39.2%","38.9%","40.8%","39.4%","41.1%","39.2%","41.1%","+199 bps","+172 bps","+199 bps"
"NPL","1.28%","1.35%","1.17%","1.23%","1.32%","1.3%","1.3%","+4 bps","+9 bps","+4 bps"
"Credit costs (LTM)","1.1%","1.0%","0.8%","0.7%","0.6%","1.1%","0.6%","-50 bps","-12 bps","-50 bps"
"Coverage ratio","101.0%","103.4%","113.8%","111.4%","106.4%","101.0%","106.4%","+534 bps","-507 bps","+534 bps"
"Capital and liquidity",2Q24,3Q24,4Q24,1Q25,2Q25,6M24,6M25,"6M25 vs 6M24","2Q25 vs 1Q25","2Q25 vs 2Q24"
"Basel II CAR","14.5%","15.1%","15.4%","15.3%","15.0%","14.5%","15.0%","+45 bps","-38 bps","+45 bps"
"Basel II Tier 1 ratio","14.2%","14.6%","14.7%","14.7%","14.3%","14.2%","14.3%","+10 bps","-46 bps","+10 bps"
"Total Risk Weighted Assets",965340,978341,986690,1028886,1105897,965340,1105897,"14.6%","7.5%","14.6%"
"ST fundings to MLT loans2","24.2%","24.2%","26.5%","27.1%","26.4%","24.2%","26.4%","+220 bps","-70 bps","+220 bps"
"LDR2","79.6%","82.2%","77.1%","80.1%","82.4%","79.6%","82.4%","+280 bps","+230 bps","+280 bps"
"Profitability (VND Bn)",2Q24,3Q24,4Q24,1Q25,2Q25,6M24,6M25,"6M25 vs 6M24","2Q25 vs 1Q25","2Q25 vs 2Q24"
"Net interest income",9478,8929,8602,8305,9137,17977,17442,"-3.0%","10.0%","-3.6%"
"Non-interest income",3942,2826,953,3306,3606,7704,6912,"-10.3%","9.1%","-8.5%"
"Total operating income",13420,11754,9555,11611,12743,25681,24354,"-5.2%","9.7%","-5.0%"
"Operating expenses",(3949),(3431),(4741),(3285),(3831),(7198),(7116),"-1.1%","16.6%","-3.0%"
"Profit before tax",7827,7214,4696,7236,7899,15628,15135,"-3.2%","9.2%","0.9%"
"NFI/TOI3","23.3%","21.9%","24.8%","22.0%","24.4%","23.2%","23.2%","+7 bps","+243 bps","+107 bps"
"CIR","29.4%","29.2%","49.6%","28.3%","30.1%","28.0%","29.2%","+119 bps","+177 bps","+63 bps"
"ROA (LTM)","2.6%","2.6%","2.4%","2.3%","2.2%","2.6%","2.2%","-38 bps","-6 bps","-38 bps"
"ROE (LTM)","16.5%","16.8%","15.5%","14.9%","14.5%","16.5%","14.5%","-199 bps","-39 bps","-199 bps"
"NIM (LTM)","4.3%","4.3%","4.2%","4.0%","3.7%","4.3%","3.7%","-55 bps","-22 bps","-55 bps"
"Cost of funds","3.2%","3.4%","3.4%","3.4%","3.5%","3.3%","3.5%","+19 bps","+6 bps","+31 bps"
"""

# Đọc dữ liệu vào DataFrame của pandas
df = pd.read_csv(io.StringIO(csv_data))
df.set_index(df.columns[0], inplace=True)

# Chuẩn bị dữ liệu
quarters = ['2Q24', '3Q24', '4Q24', '1Q25', '2Q25']
# Loại bỏ ký tự '%' và chuyển đổi sang số
npl_ratio = df.loc['NPL', quarters].str.replace('%', '').astype(float)
coverage_ratio = df.loc['Coverage ratio', quarters].str.replace('%', '').astype(float)
credit_costs = df.loc['Credit costs (LTM)', quarters].str.replace('%', '').astype(float)

# Vẽ biểu đồ
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax1 = plt.subplots(figsize=(12, 7))

# Trục 1 cho NPL và Chi phí tín dụng (biểu đồ đường)
color = 'tab:red'
ax1.set_xlabel('Quý', fontsize=12)
ax1.set_ylabel('Tỷ lệ (%)', color=color, fontsize=12)
ax1.plot(quarters, npl_ratio, color=color, marker='o', linestyle='-', label='Tỷ lệ nợ xấu (NPL)')
ax1.plot(quarters, credit_costs, color='tab:orange', marker='s', linestyle='--', label='Chi phí tín dụng (LTM)')
ax1.tick_params(axis='y', labelcolor=color)
ax1.set_ylim(0, max(npl_ratio) * 1.5)

# Thêm nhãn số liệu
for i, txt in enumerate(npl_ratio):
    ax1.annotate(f'{txt}%', (quarters[i], npl_ratio.iloc[i]), textcoords="offset points", xytext=(0,10), ha='center')
for i, txt in enumerate(credit_costs):
    ax1.annotate(f'{txt}%', (quarters[i], credit_costs.iloc[i]), textcoords="offset points", xytext=(0,-15), ha='center')

# Trục 2 cho Tỷ lệ bao phủ nợ xấu (biểu đồ cột)
ax2 = ax1.twinx()
color = 'tab:blue'
ax2.set_ylabel('Tỷ lệ bao phủ nợ xấu (%)', color=color, fontsize=12)
bars = ax2.bar(quarters, coverage_ratio, color=color, alpha=0.6, label='Tỷ lệ bao phủ nợ xấu')
ax2.tick_params(axis='y', labelcolor=color)
ax2.set_ylim(min(coverage_ratio) * 0.9, max(coverage_ratio) * 1.1)

# Thêm nhãn số liệu trên cột
for bar in bars:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2.0, yval, f'{yval}%', ha='center', va='bottom')

# Định dạng biểu đồ
fig.suptitle('Chất Lượng Tài Sản và Quản Trị Rủi Ro (Q2 2024 - Q2 2025)', fontsize=16)
fig.tight_layout(rect=[0, 0.03, 1, 0.95])

# Tạo chú thích chung
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')

# Lưu biểu đồ
plt.savefig('chat_luong_tai_san.png')

print("Biểu đồ đã được tạo và lưu với tên 'chat_luong_tai_san.png'")
