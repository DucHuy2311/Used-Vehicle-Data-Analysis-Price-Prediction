# 1_Data_Visualization - Phân Tích Trực Quan Dữ Liệu

Folder này chứa toàn bộ quy trình trích xuất, làm sạch, và trực quan hóa dữ liệu về các chiếc xe ô tô từ nguồn dữ liệu thô.

---

## 📋 Cấu Trúc Folder

```
1_Data_Visualization/
├── 01_data_loading_and_cleaning.ipynb    # Tải dữ liệu, xử lý thiếu, xóa trùng, xử lý ngoại lai
├── 02_exploratory_analysis.ipynb         # EDA, thống kê, feature engineering
├── 03_distribution_analysis.ipynb        # Vẽ 10+ biểu đồ phân phối
└── README.md                             # Tài liệu này
```

---

## 📄 Nội Dung Chi Tiết Từng File

### **1. `01_data_loading_and_cleaning.ipynb`**

**Mục đích:** Tải dữ liệu từ Google Drive/CSV và thực hiện các bước làm sạch dữ liệu.

**Các bước chính:**

- ✅ Load dữ liệu từ `oto.csv`
- ✅ Kiểm tra các hàng có `Mã bản tin` null → loại bỏ
- ✅ Xóa các cột không cần (`Mã bản tin`, `URL`)
- ✅ Xóa các bản ghi trùng lặp
- ✅ **Chuẩn hóa giá tiền:** Từ format "X tỉ" hoặc "X triệu" → số thực (VND)
- ✅ **Chuẩn hóa số km:** Loại bỏ dấu "." và chuyển sang số
- ✅ **Chuẩn hóa năm sản xuất:** Chuyển sang float
- ✅ Xử lý missing values:
  - Numeric (Số km đã đi): Dùng **median** để fill
  - Categorical: Dùng **"Unknown"** để fill
- ✅ **Xử lý outliers** bằng **phương pháp IQR** (Interquartile Range)
  - Loại bỏ các giá trị < Q1 - 1.5×IQR hoặc > Q3 + 1.5×IQR
- ✅ Lưu dữ liệu đã làm sạch vào `data_cleaned.csv`

**Output:** `data_cleaned.csv` (dữ liệu sạch)

---

### **2. `02_exploratory_analysis.ipynb`**

**Mục đích:** Khám phá dữ liệu thông qua thống kê, tương quan, và feature engineering.

**Các bước chính:**

- ✅ Load dữ liệu từ `data_cleaned.csv`
- ✅ **Thống kê mô tả:** Mean, Median, Std, Min, Max
- ✅ **Feature Engineering:**
  - Tách **Hãng xe** (từ đầu tiên của `Tên xe`)
  - Tách **Dòng xe** (các từ giữa của `Tên xe`)
  - Tách **Thành phố** (phần cuối của `Địa điểm`)
- ✅ **Kiểm tra chất lượng dữ liệu:** Unique values, distribution
- ✅ **Phân tích tương quan:** Heatmap correlation giữa các biến số
- ✅ Lưu dữ liệu với features mới vào `data_with_features.csv`

**Output:** `data_with_features.csv`, `correlation_matrix.png`

---

### **3. `03_distribution_analysis.ipynb`**

**Mục đích:** Vẽ các biểu đồ chi tiết để hiểu rõ phân phối các feature.

**Các biểu đồ chính (10+ charts):**

| STT | Biểu Đồ          | Mô Tả                                        |
| --- | ---------------- | -------------------------------------------- |
| 1   | **Boxplot**      | Giá tiền & Số km (phát hiện outliers)        |
| 2   | **Histogram**    | Phân phối giá xe (dạng bell curve)           |
| 3   | **Scatter Plot** | Mối quan hệ giá vs km (negative correlation) |
| 4   | **Countplot**    | Phân phối theo năm sản xuất                  |
| 5   | **Barplot**      | Top 10 hãng xe (Toyota dẫn đầu)              |
| 6   | **Barplot**      | Top 10 kiểu dáng phổ biến                    |
| 7   | **Barplot**      | Phân phối loại nhiên liệu (Xăng vs Diesel)   |
| 8   | **Pie Chart**    | Xuất xứ xe (Nhập khẩu vs Trong nước)         |
| 9   | **Barplot**      | Hộp số (Tự động vs Số sàn)                   |
| 10  | **Barplot**      | Top 10 tỉnh thành bán xe nhiều nhất          |

**Outputs:** 10 file PNG tương ứng

---

## 🎯 Luồng Dữ Liệu

```
oto.csv (gốc)
    ↓
[01_data_loading_and_cleaning.ipynb]
    ↓
data_cleaned.csv
    ↓
[02_exploratory_analysis.ipynb]
    ↓
data_with_features.csv + correlation_matrix.png
    ↓
[03_distribution_analysis.ipynb]
    ↓
10+ PNG files (biểu đồ phân phối)
```

---

## 💡 Insights Chính Từ Phân Tích

### **Về Giá Tiền:**

- 📊 Phân phối gần như chuẩn (normal distribution)
- 💰 Giá trung bình: ~500-800 triệu VND
- 📈 Có số lượng xe cao cấp (>1 tỷ VND)

### **Về Hãng Xe:**

- 🚗 **Toyota** dẫn đầu (hơn 30% dữ liệu)
- 🚗 Hãng Châu Á chiếm ưu thế (Toyota, Kia, Hyundai)
- 🚗 Chỉ 1 hãng Châu Âu (Mercedes-Benz) trong top 10

### **Về Số km:**

- 📉 Có **mối quan hệ âm** với giá: km càng cao → giá càng thấp
- 🔴 Các xe cao cấp thường có km thấp

### **Về Xuất Xứ:**

- ✈️ Xe nhập khẩu chiếm phần lớn
- 🏭 Số xe sản xuất trong nước ít hơn

### **Về Địa Phương:**

- 📍 TP.HCM, Hà Nội chiếm phần lớn thị trường
- 🏪 Thị trường xe tập trung ở các thành phố lớn

---

## 🛠️ Cách Sử Dụng

### **Chạy lần lượt:**

```
1. Mở 01_data_loading_and_cleaning.ipynb → Run All
2. Mở 02_exploratory_analysis.ipynb → Run All
3. Mở 03_distribution_analysis.ipynb → Run All
```

### **Lưu ý:**

- Đảm bảo file CSV gốc nằm trong cùng folder hoặc đúng path
- Các file output (CSV, PNG) sẽ được lưu trong cùng folder
- Đối với Google Drive, sử dụng path: `drive/MyDrive/KHDL/...`

---

## 📦 Thư Viện Cần Thiết

```bash
pip install pandas numpy matplotlib seaborn scipy
```

---

## 📊 Kết Quả Cuối Cùng

Sau khi chạy xong toàn bộ:

- ✅ **File CSV sạch:** `data_with_features.csv` (sẵn sàng cho Machine Learning)
- ✅ **10+ biểu đồ:** Để báo cáo và trình bày
- ✅ **Heatmap tương quan:** Để chọn features cho model

---

## 🔗 Liên Kết

- **Folder tiếp theo:** `2_Model_Training/` (sử dụng file `data_with_features.csv`)
- **File gốc:** `Trực quan .ipynb` (trước khi refactor)

---

**Tác giả:** Data Science Team  
**Ngày cập nhật:** 2026-05-29
