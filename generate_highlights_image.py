import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import io

# Dữ liệu đầy đủ từ file CSV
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

# Đọc dữ liệu vào DataFrame
df = pd.read_csv(io.StringIO(csv_data))
df.set_index(df.columns[0], inplace=True)

# Chọn 6 số liệu nổi bật
highlights = {
    "Tổng tài sản": {
        "value": f"{int(df.loc['Total assets', '2Q25']):,} Tỷ đồng",
        "growth": f"Tăng {df.loc['Total assets', '6M25 vs 6M24']}"
    },
    "Tiền gửi khách hàng": {
        "value": f"{int(df.loc['Deposits from customers', '2Q25']):,} Tỷ đồng",
        "growth": f"Tăng {df.loc['Deposits from customers', '6M25 vs 6M24']}"
    },
    "Lợi nhuận trước thuế": {
        "value": f"{int(df.loc['Profit before tax', '6M25']):,} Tỷ đồng",
        "growth": f"{df.loc['Profit before tax', '6M25 vs 6M24']} so với cùng kỳ"
    },
    "Tỷ lệ CASA": {
        "value": f"{df.loc['CASA', '2Q25']}",
        "growth": f"{df.loc['CASA', '6M25 vs 6M24']} so với cùng kỳ"
    },
    "Tỷ lệ nợ xấu (NPL)": {
        "value": f"{df.loc['NPL', '2Q25']}",
        "growth": f"{df.loc['NPL', '6M25 vs 6M24']} so với cùng kỳ"
    },
    "Tỷ lệ an toàn vốn (CAR)": {
        "value": f"{df.loc['Basel II CAR', '2Q25']}",
        "growth": f"{df.loc['Basel II CAR', '6M25 vs 6M24']} so với cùng kỳ"
    }
}

# Cấu hình ảnh
width, height = 1000, 700
bg_color = (255, 255, 255)
img = Image.new('RGB', (width, height), color=bg_color)
draw = ImageDraw.Draw(img)

# Cấu hình font
try:
    title_font = ImageFont.truetype("Arial.ttf", 40)
    metric_font = ImageFont.truetype("Arial.ttf", 24)
    value_font = ImageFont.truetype("Arial.ttf", 28)
    growth_font = ImageFont.truetype("Arial.ttf", 20)
except IOError:
    title_font = ImageFont.load_default()
    metric_font = ImageFont.load_default()
    value_font = ImageFont.load_default()
    growth_font = ImageFont.load_default()

# Vẽ tiêu đề
title_text = "6 Số Liệu Tài Chính Nổi Bật - 6 Tháng Đầu Năm 2025"
draw.text((width/2, 50), title_text, font=title_font, fill=(0, 0, 139), anchor="ms")

# Vẽ các số liệu
x_start, y_start = 100, 150
box_height, y_gap = 150, 30
box_width = (width - 2 * x_start - y_gap) / 2

for i, (metric, data) in enumerate(highlights.items()):
    row = i // 2
    col = i % 2
    
    box_x = x_start + col * (box_width + y_gap)
    box_y = y_start + row * (box_height + y_gap)
    
    # Vẽ khung
    draw.rectangle([box_x, box_y, box_x + box_width, box_y + box_height], outline=(0, 0, 139), width=2)
    
    # Vẽ tên chỉ số
    draw.text((box_x + 20, box_y + 20), metric, font=metric_font, fill=(0, 0, 0))
    
    # Vẽ giá trị
    draw.text((box_x + 20, box_y + 60), data['value'], font=value_font, fill=(0, 100, 0))
    
    # Vẽ tăng trưởng
    draw.text((box_x + 20, box_y + 110), data['growth'], font=growth_font, fill=(139, 0, 0))

# Lưu ảnh
img.save('financial_highlights.png')
print("Ảnh thống kê đã được tạo và lưu với tên 'financial_highlights.png'")
