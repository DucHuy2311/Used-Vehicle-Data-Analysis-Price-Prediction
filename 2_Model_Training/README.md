# 2_Model_Training - Xây Dựng và Đánh Giá Mô Hình Machine Learning

Folder này chứa toàn bộ quy trình xây dựng mô hình dự đoán giá ô tô: từ chuẩn bị dữ liệu, huấn luyện 3 mô hình, cho đến đánh giá hiệu suất và phân tích Feature Importance.

---

## 📋 Cấu Trúc Folder

```
2_Model_Training/
├── 01_data_preprocessing.ipynb      # Chuẩn bị dữ liệu cho ML
├── 02_model_training.ipynb          # Huấn luyện 3 mô hình
├── 03_model_evaluation.ipynb        # Đánh giá & Feature Importance
└── README.md                        # Tài liệu này
```

---

## 📄 Nội Dung Chi Tiết Từng File

### **1. `01_data_preprocessing.ipynb`**

**Mục đích:** Chuẩn bị dữ liệu từ thư mục Data Visualization cho các mô hình ML.

**Các bước chính:**

- ✅ **Load dữ liệu:** Đọc file `data_with_features.csv` từ folder `1_Data_Visualization`
- ✅ **Drop columns không cần:** Xóa `Ngày đăng tin`, `Địa điểm`, `Tên xe` (không dùng cho model)
- ✅ **Remove duplicates:** Xóa các bản ghi trùng
- ✅ **Scale numeric features:**
  - Dùng **StandardScaler** để chuẩn hóa `Số km đã đi`
  - Đưa tất cả features về cùng scale để model hoạt động tốt hơn
- ✅ **One-hot encoding:**
  - Xác định cột categorical: `Kiểu dáng`, `Nhiên liệu`, `Xuất xứ`, `Hộp số`, `Hãng xe`, `Dòng xe`, `Thành phố`
  - Chuyển text → binary features (ví dụ: `Kiểu dáng_Sedan`, `Kiểu dáng_SUV`, ...)
  - Sử dụng `drop_first=True` để tránh multicollinearity
- ✅ **Prepare X, y:**
  - **X** (features): Tất cả cột trừ `Giá tiền`
  - **y** (target): `Giá tiền`
- ✅ **Train-test split:**
  - 70% train, 30% test
  - `random_state=42` để reproducibility
- ✅ **Save outputs:**
  - `X_train.csv`, `X_test.csv` (features)
  - `y_train.csv`, `y_test.csv` (target)
  - `feature_names.txt` (tên các features)

**Output:** 5 file CSV + 1 file TXT

---

### **2. `02_model_training.ipynb`**

**Mục đích:** Huấn luyện 3 mô hình Machine Learning khác nhau.

**Các mô hình:**

| Mô Hình   | Tên Đầy Đủ                | Đặc Điểm                                 | Khi Nào Dùng             |
| --------- | ------------------------- | ---------------------------------------- | ------------------------ |
| **LR**    | Linear Regression         | Đơn giản, tuyến tính                     | Baseline, dễ giải thích  |
| **Ridge** | Ridge Regression          | Có regularization (L2), giảm overfitting | Khi có multicollinearity |
| **SVR**   | Support Vector Regression | Phi tuyến, flexible kernel               | Khi data phức tạp        |

**Các bước chính:**

- ✅ **Load dữ liệu:** Đọc 4 file CSV từ notebook trước
- ✅ **Model 1: Linear Regression**
  ```
  y = b + w1*x1 + w2*x2 + ... + wn*xn
  ```

  - Đơn giản, dễ hiểu
  - Lưu vào `model_linear_regression.pkl`
- ✅ **Model 2: Ridge Regression**
  ```
  Loss = MSE + alpha * (sum of squared coefficients)
  ```

  - Thêm penalty term để giảm magnitude của coefficients
  - Alpha = 0.2 (hyperparameter tuning)
  - Lưu vào `model_ridge.pkl`
- ✅ **Model 3: Support Vector Regression**

  ```
  Kernel: RBF (Radial Basis Function)
  C=10 (margin tolerance), Epsilon=0.1
  ```

  - Mô hình phi tuyến, có thể capture relationships phức tạp
  - RBF kernel: có thể xử lý non-linear relationships tốt
  - Lưu vào `model_svr.pkl`

- ✅ **Predictions:**
  - Dự đoán trên test set cho 3 mô hình
  - So sánh 20 predictions đầu tiên
  - Lưu vào `predictions_all_models.csv`

**Output:** 3 file `.pkl` + 1 file CSV

---

### **3. `03_model_evaluation.ipynb`**

**Mục đích:** Đánh giá hiệu suất các mô hình, vẽ biểu đồ, phân tích Feature Importance.

**Các metrics đánh giá:**

| Metric       | Công Thức              | Ý Nghĩa                            | Tốt hơn là?   |
| ------------ | ---------------------- | ---------------------------------- | ------------- |
| **MAE**      | `mean(\|y - ŷ\|)`      | Sai số tuyệt đối trung bình        | Nhỏ hơn tốt   |
| **RMSE**     | `sqrt(mean((y - ŷ)²))` | Căn bậc 2 MSE (phạt lỗi lớn)       | Nhỏ hơn tốt   |
| **R² Score** | `1 - SSres/SStot`      | Phần trăm variance được giải thích | Gần 1 tốt hơn |
| **MSE**      | `mean((y - ŷ)²)`       | Sai số bình phương trung bình      | Nhỏ hơn tốt   |

**Các bước chính:**

- ✅ **Load mô hình & dữ liệu:**
  - Load 3 models từ `.pkl`
  - Load predictions từ CSV
  - Load feature names

- ✅ **Tính metrics:**
  - MAE, MSE, RMSE, R² cho 3 mô hình
  - Tạo bảng so sánh

- ✅ **Vẽ 7 biểu đồ chính:**
  1. **`01_metrics_comparison.png`** - So sánh 4 metrics
     - MAE, RMSE, R², MSE
     - Giúp chọn mô hình tốt nhất

  2. **`02_lr_actual_vs_predicted.png`** - Linear Regression
     - Scatter plot: predicted vs actual
     - Đường đỏ: perfect prediction

  3. **`03_ridge_actual_vs_predicted.png`** - Ridge Regression

  4. **`04_svr_actual_vs_predicted.png`** - SVR

  5. **`05_lr_residuals_analysis.png`** - Phân tích sai số
     - Left: Residuals vs Predicted (kiểm tra bias)
     - Right: Distribution của residuals

  6. **`06_lr_feature_importance.png`** - Feature Importance (Linear)
     - Top 15 features có ảnh hưởng lớn nhất
     - Red bars: negative effect (giá cao hơn)
     - Green bars: positive effect (giá thấp hơn)

  7. **`07_ridge_feature_importance.png`** - Feature Importance (Ridge)

- ✅ **Feature Importance Analysis:**
  - Lấy coefficients từ Linear Regression và Ridge
  - Features với coefficient cao = ảnh hưởng lớn tới giá
  - Ví dụ:
    - Hãng xe Toyota: có thể tăng giá (+)
    - Số km cao: giảm giá (-)

- ✅ **Save outputs:**
  - `model_metrics.csv` - Bảng metrics
  - `feature_importance.csv` - Coefficients của tất cả features
  - `detailed_results.csv` - Chi tiết từng prediction + error

**Output:** 7 file PNG + 3 file CSV

---

## 🎯 Luồng Dữ Liệu

```
data_with_features.csv (từ folder 1)
    ↓
[01_data_preprocessing.ipynb]
    ↓
X_train.csv, X_test.csv, y_train.csv, y_test.csv
    ↓
[02_model_training.ipynb]
    ↓
model_lr.pkl, model_ridge.pkl, model_svr.pkl
+ predictions_all_models.csv
    ↓
[03_model_evaluation.ipynb]
    ↓
7 PNG files + 3 CSV files (metrics, importance, results)
```

---

## 📊 Kết Quả Dự Kiến

### **Metrics thường thấy:**

- **Linear Regression R² ≈ 0.70-0.80** (tuyến tính, đơn giản)
- **Ridge R² ≈ 0.70-0.80** (tương tự Linear, nhưng ổn định hơn)
- **SVR R² ≈ 0.75-0.85** (phi tuyến, có thể tốt hơn)

### **Top Features thường ảnh hưởng tới giá:**

- 📍 **Hãng xe**: Toyota, Lexus (+), cũ/low-end (-)
- 📍 **Năm sản xuất**: Xe mới → giá cao
- 📍 **Số km đã đi**: Càng ít km → giá cao
- 📍 **Loại nhiên liệu**: Xăng vs Diesel
- 📍 **Kiểu dáng**: SUV/Premium → giá cao

---

## 🛠️ Cách Sử Dụng

### **Chạy lần lượt:**

```
1. Mở 01_data_preprocessing.ipynb → Run All
   (tạo X_train, X_test, y_train, y_test)

2. Mở 02_model_training.ipynb → Run All
   (huấn luyện 3 models, tạo predictions)

3. Mở 03_model_evaluation.ipynb → Run All
   (đánh giá, vẽ biểu đồ, feature importance)
```

### **Lưu ý:**

- File `data_with_features.csv` phải nằm trong `../1_Data_Visualization/`
- Hoặc copy sang folder này và sửa path trong code
- Các file output sẽ được lưu trong folder hiện tại

---

## 📈 Chọn Mô Hình Tốt Nhất

**So sánh các khía cạnh:**

| Khía Cạnh       | Linear | Ridge | SVR    |
| --------------- | ------ | ----- | ------ |
| Tốc độ          | ⚡⚡⚡ | ⚡⚡  | ⚡     |
| Độ chính xác    | 🎯🎯   | 🎯🎯  | 🎯🎯🎯 |
| Giải thích được | ✅     | ✅    | ❌     |
| Overfit risk    | ❌     | ✅    | ⚠️     |

**Khuyến nghị:**

- 🏆 **SVR** - Nếu độ chính xác là ưu tiên
- 🏆 **Ridge** - Nếu muốn cân bằng giữa chính xác và giải thích
- 🏆 **Linear** - Nếu muốn model đơn giản, dễ deploy

---

## 📦 Thư Viện Cần Thiết

```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

---

## 🔗 Liên Kết

- **Folder trước:** `1_Data_Visualization/` (cung cấp dữ liệu sạch)
- **File gốc:** `Model.ipynb` (trước khi refactor)

---

**Tác giả:** Data Science Team  
**Ngày cập nhật:** 2026-05-29
