import os
from image_generator import generate_image

print("\n--- Sử dụng API Gemini để tạo ảnh từ prompt ---")

prompt_text = '''
        Focus Area 1: Wealth Management & Priority Banking
        This is a business segment focused on providing comprehensive financial and investment solutions for the Affluent and Priority segments. 
        Products are not only deposits but also fund certificates, bonds, investment insurance products, and specialized financial consulting services.
    '''

output_image_filename = "tech_f1.png"
# Giữ nguyên logic lấy API key từ biến môi trường như trong tệp gốc
api_key = os.getenv("API_KEY", "sk-1234")

if not api_key or api_key == "sk-1234":
    print("Cảnh báo: Biến môi trường API_KEY chưa được đặt hoặc đang sử dụng giá trị mặc định 'sk-1234'.")
    print("Vui lòng đặt API key hợp lệ của bạn và thử lại.")
else:
    print(f"Đang tạo ảnh với prompt: '{prompt_text[:50]}...'\n")
    # Gọi hàm generate_image từ image_generator.py
    generate_image(
        api_key=api_key,
        prompt=prompt_text,
        output_path=output_image_filename,
        aspect_ratio="1:1"  # Giữ nguyên tỉ lệ ảnh từ tệp gốc
    )

print("\nThao tác hoàn tất. File ảnh (nếu thành công) sẽ được lưu vào thư mục hiện tại.")
