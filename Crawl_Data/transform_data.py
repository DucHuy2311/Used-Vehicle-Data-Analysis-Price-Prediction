import pandas as pd
import re

# Đọc file dữ liệu thô từ oto.com.vn
input_file = 'results/csv/oto2_com_vn_cars.csv'
output_file = 'results/csv/oto.csv'

print("📂 Đang đọc file dữ liệu thô...")
df = pd.read_csv(input_file)

print(f"📊 Kích thước dữ liệu ban đầu: {df.shape[0]} dòng, {df.shape[1]} cột")

# 1. Đổi tên cột từ tiếng Anh sang tiếng Việt
column_mapping = {
    'ad_id': 'Mã bản tin',
    'title': 'Tên xe',
    'price': 'Giá tiền',
    'date_posted': 'Ngày đăng tin',
    'manufacture_year': 'Năm sản xuất',
    'fuel': 'Nhiên liệu',
    'body_style': 'Kiểu dáng',
    'condition': 'Tình trạng',
    'km_driven': 'Số km đã đi',
    'transmission': 'Hộp số',
    'origin': 'Xuất xứ',
    'location': 'Địa điểm',
    'url': 'URL'
}

df = df.rename(columns=column_mapping)
print("✅ Đã đổi tên các cột sang tiếng Việt")

# 2. Làm sạch cột 'Địa điểm' (xóa tiền tố "Tỉnh thành:\n" và khoảng trắng thừa)
def clean_location(location):
    """
    Xóa tiền tố "Tỉnh thành:" cùng với các khoảng thụt dòng/khoảng trắng thừa
    Ví dụ: "Tỉnh thành:\n                        Tp.HCM" -> "Tp.HCM"
    """
    if pd.isna(location):
        return location
    
    # Sử dụng regex để xóa "Tỉnh thành:" cùng toàn bộ khoảng trắng/tab/newline sau nó
    cleaned = re.sub(r'Tỉnh thành:\s+', '', str(location))
    return cleaned.strip()

df['Địa điểm'] = df['Địa điểm'].apply(clean_location)
print("✅ Đã làm sạch cột 'Địa điểm'")

# 3. Kiểm tra dữ liệu sau xử lý
print(f"\n📊 Kích thước dữ liệu sau xử lý: {df.shape[0]} dòng, {df.shape[1]} cột")
print("✔ Giữ nguyên số lượng dòng:", df.shape[0] == 20011, "(20.011 dòng)")

# 4. Xuất file mới với encoding utf-8-sig để tránh lỗi font tiếng Việt khi mở Excel
df.to_csv(output_file, index=False, encoding='utf-8-sig')
print(f"\n✅ Đã xuất file thành công: {output_file}")

# 5. Hiển thị sample dữ liệu sau khi biến đổi
print("\n📋 Sample dữ liệu sau biến đổi (5 dòng đầu):")
print(df.head())

print("\n🔍 Sample cột 'Địa điểm' sau làm sạch (20 dòng):")
print(df['Địa điểm'].head(20).tolist())

print("\n✨ Biến đổi dữ liệu thành công!")
