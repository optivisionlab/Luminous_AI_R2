import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import io

# Dữ liệu từ file CSV
csv_data = """
"Balance sheet (VND Bn)",2Q24,3Q24,4Q24,1Q25,2Q25,6M24,6M25,"6M25 vs 6M24","2Q25 vs 1Q25","2Q25 vs 2Q24"
"Total assets",908307,927053,978799,989216,1037645,908307,1037645,"14.2%","4.9%","14.2%"
"Deposits from customers",495977,514467,564536,569855,589078,495977,589078,"18.8%","3.4%","18.8%"
"""

# Đọc dữ liệu vào pandas DataFrame
df = pd.read_csv(io.StringIO(csv_data))

# Đặt cột đầu tiên làm chỉ mục
df.set_index(df.columns[0], inplace=True)

# Lấy dữ liệu cho "Total assets" và "Deposits from customers" cho các quý
quarters = ['2Q24', '3Q24', '4Q24', '1Q25', '2Q25']
chart_data = df.loc[["Total assets", "Deposits from customers"], quarters].T

# Chuyển đổi dữ liệu sang dạng số
chart_data = chart_data.astype(float)

# Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(12, 8))
chart_data.plot(kind='bar', ax=ax, width=0.8)

# Cấu hình biểu đồ
plt.title('Tăng trưởng Quy mô Bền vững (Đơn vị: Tỷ đồng)', fontsize=18, fontweight='bold')
plt.xlabel('Quý', fontsize=12)
plt.ylabel('Số tiền (Tỷ đồng)', fontsize=12)
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend(title='Chỉ tiêu', fontsize=11)

# Định dạng trục y để hiển thị số dễ đọc hơn
formatter = mticker.FuncFormatter(lambda x, p: format(int(x), ','))
ax.yaxis.set_major_formatter(formatter)

# Thêm nhãn dữ liệu trên mỗi cột
for p in ax.patches:
    ax.annotate(format(int(p.get_height()), ','),
                (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='center',
                xytext=(0, 9),
                textcoords='offset points',
                fontsize=10)

# Thêm text box tóm tắt
summary_text = (
    'Tăng trưởng 6 tháng đầu năm 2025:\n'
    '-------------------------------------\n'
    '- Tổng tài sản: 1,037,645 tỷ đồng (+14.2% so với cùng kỳ)\n'
    '- Tiền gửi khách hàng: 589,078 tỷ đồng (+18.8% so với cùng kỳ)'
)
props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
ax.text(0.02, 0.95, summary_text, transform=ax.transAxes, fontsize=12,
        verticalalignment='top', bbox=props)


plt.tight_layout()

# Lưu biểu đồ
plt.savefig('sustainable_growth_chart.png')

print("Biểu đồ đã được tạo và lưu với tên 'sustainable_growth_chart.png'")
