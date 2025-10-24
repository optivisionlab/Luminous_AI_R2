import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import io

# Dữ liệu từ file CSV
csv_data = """
"Capital and liquidity",2Q24,3Q24,4Q24,1Q25,2Q25,6M24,6M25,"6M25 vs 6M24","2Q25 vs 1Q25","2Q25 vs 2Q24"
"Basel II CAR","14.5%","15.1%","15.4%","15.3%","15.0%","14.5%","15.0%","+45 bps","-38 bps","+45 bps"
"Basel II Tier 1 ratio","14.2%","14.6%","14.7%","14.7%","14.3%","14.2%","14.3%","+10 bps","-46 bps","+10 bps"
"Total Risk Weighted Assets",965340,978341,986690,1028886,1105897,965340,1105897,"14.6%","7.5%","14.6%"
"ST fundings to MLT loans2","24.2%","24.2%","26.5%","27.1%","26.4%","24.2%","26.4%","+220 bps","-70 bps","+220 bps"
"LDR2","79.6%","82.2%","77.1%","80.1%","82.4%","79.6%","82.4%","+280 bps","+230 bps","+280 bps"
"""

# Đọc dữ liệu vào pandas DataFrame
df = pd.read_csv(io.StringIO(csv_data))

# Đặt cột đầu tiên làm chỉ mục
df.set_index(df.columns[0], inplace=True)

# Lấy dữ liệu cho "Basel II CAR" cho các quý
quarters = ['2Q24', '3Q24', '4Q24', '1Q25', '2Q25']
# Bỏ ký tự '%' và chuyển sang dạng số
car_data = df.loc["Basel II CAR", quarters].str.replace('%', '').astype(float)

# Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(12, 8))
car_data.plot(kind='line', ax=ax, marker='o', linestyle='-', color='b')

# Cấu hình biểu đồ
plt.title('Tỷ lệ An toàn vốn (CAR) theo Basel II', fontsize=18, fontweight='bold')
plt.xlabel('Quý', fontsize=12)
plt.ylabel('Tỷ lệ (%)', fontsize=12)
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.ylim(14, 16) # Đặt giới hạn trục y để làm nổi bật sự thay đổi

# Định dạng trục y để hiển thị ký tự '%'
ax.yaxis.set_major_formatter(mticker.PercentFormatter())

# Thêm nhãn dữ liệu trên mỗi điểm
for i, value in enumerate(car_data):
    ax.text(i, value + 0.05, f'{value}%', ha='center')

# Thêm text box tóm tắt
summary_text = (
    'An toàn Vốn và Thanh khoản:\n'
    '-------------------------------------\n'
    '- Tỷ lệ an toàn vốn (CAR) theo Basel II\n'
    '  duy trì ở mức cao 15.0% trong Q2/2025,\n'
    '  khẳng định nền tảng vốn vững chắc.'
)
props = dict(boxstyle='round', facecolor='lightblue', alpha=0.5)
ax.text(0.02, 0.95, summary_text, transform=ax.transAxes, fontsize=12,
        verticalalignment='top', bbox=props)

plt.tight_layout()

# Lưu biểu đồ
plt.savefig('capital_safety_chart.png')

print("Biểu đồ đã được tạo và lưu với tên 'capital_safety_chart.png'")
