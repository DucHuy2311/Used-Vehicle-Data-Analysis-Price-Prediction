# Dự Án Phân Tích & Dự Đoán Giá Ô Tô

## Refactored Project Structure - Modular & Professional

Dự án này được tái cấu trúc từ 2 notebook lớn (`Model.ipynb` và `Trực quan .ipynb`) thành một cấu trúc **modular, chuyên nghiệp, và dễ bảo trì**.

---

## 🏗️ Cấu Trúc Thư Mục

```
BTL_KHDL/
│
├── 1_Data_Visualization/          📊 Trực quan hóa & EDA
│   ├── 01_data_loading_and_cleaning.ipynb    [Load dữ liệu thô, làm sạch]
│   ├── 02_exploratory_analysis.ipynb         [EDA, feature engineering]
│   ├── 03_distribution_analysis.ipynb        [Vẽ 10+ biểu đồ phân phối]
│   ├── README.md                             [Chi tiết folder 1]
│   ├── data_cleaned.csv                      [Output từ notebook 1]
│   ├── data_with_features.csv                [Output từ notebook 2]
│   └── *.png                                 [Output biểu đồ từ notebook 3]
│
├── 2_Model_Training/              🤖 Machine Learning Pipeline
│   ├── 01_data_preprocessing.ipynb           [Chuẩn bị dữ liệu cho ML]
│   ├── 02_model_training.ipynb               [Huấn luyện 3 models]
│   ├── 03_model_evaluation.ipynb             [Đánh giá, feature importance]
│   ├── README.md                             [Chi tiết folder 2]
│   ├── X_train.csv, X_test.csv              [Features]
│   ├── y_train.csv, y_test.csv              [Target]
│   ├── model_*.pkl                           [Trained models]
│   ├── *.csv                                 [Results & metrics]
│   └── *.png                                 [Evaluation charts]
│
├── Model.ipynb                    [File gốc - chưa refactor]
├── Trực quan .ipynb               [File gốc - chưa refactor]
└── README_MAIN.md                 [File này - Hướng dẫn chung]
```

---

## 📚 Roadmap - Chạy Theo Thứ Tự

### **Phase 1: Data Visualization & Exploration** 📊

**Folder:** `1_Data_Visualization/`

```
1️⃣ 01_data_loading_and_cleaning.ipynb
   • Load CSV từ Google Drive
   • Xóa missing values & duplicates
   • Xử lý outliers (IQR method)
   • Output: data_cleaned.csv

2️⃣ 02_exploratory_analysis.ipynb
   • Thống kê mô tả
   • Feature engineering (Hãng xe, Dòng xe, Thành phố)
   • Phân tích tương quan
   • Output: data_with_features.csv + correlation_matrix.png

3️⃣ 03_distribution_analysis.ipynb
   • Vẽ 10+ biểu đồ phân phối
   • Boxplot, histogram, scatter, countplot, pie chart
   • Output: 10 PNG files
```

**Mục đích:** Hiểu rõ dữ liệu, phát hiện patterns & anomalies, chuẩn bị cho ML.

---

### **Phase 2: Model Training & Evaluation** 🤖

**Folder:** `2_Model_Training/`

```
1️⃣ 01_data_preprocessing.ipynb
   • Load data_with_features.csv từ folder 1
   • Scale numeric features (StandardScaler)
   • One-hot encoding categorical features
   • Train-test split (70:30)
   • Output: X_train, X_test, y_train, y_test + feature_names.txt

2️⃣ 02_model_training.ipynb
   • Huấn luyện 3 models:
     - Linear Regression (baseline)
     - Ridge Regression (L2 regularization)
     - SVR (Support Vector Regression)
   • Output: 3 .pkl files + predictions_all_models.csv

3️⃣ 03_model_evaluation.ipynb
   • Tính 4 metrics: MAE, MSE, RMSE, R²
   • Vẽ 7 biểu đồ:
     - Metrics comparison
     - Actual vs Predicted (3 charts)
     - Residuals analysis
     - Feature Importance (2 charts)
   • Output: 7 PNG files + 3 CSV files
```

**Mục đích:** Xây dựng, huấn luyện, và đánh giá các mô hình ML; chọn model tốt nhất.

---

## 💡 Các Kỹ Thuật Chính

### **Data Cleaning**

- ✅ Xử lý missing values: median fill (numeric), "Unknown" (categorical)
- ✅ Xóa duplicates
- ✅ Xử lý outliers: **IQR method** (Q1 - 1.5×IQR, Q3 + 1.5×IQR)
- ✅ Chuẩn hóa: giá (tỉ→VND), km (remove dots), year (→float)

### **Feature Engineering**

- ✅ Tách hãng xe từ tên xe
- ✅ Tách dòng xe từ tên xe
- ✅ Tách thành phố từ địa điểm
- ✅ One-hot encoding cho 7 cột categorical
- ✅ Total features: **50+** (sau encoding)

### **Scaling**

- ✅ **StandardScaler** cho `Số km đã đi` (mean=0, std=1)
- ✅ Giúp model training nhanh hơn & ổn định hơn

### **Train-Test Split**

- ✅ 70% train (để học), 30% test (để đánh giá)
- ✅ `random_state=42` → reproducible results

### **Models Được Thử**

1. **Linear Regression**: Đơn giản, nhanh, giải thích được
2. **Ridge Regression**: Thêm L2 penalty → giảm overfitting
3. **Support Vector Regression**: Phi tuyến, flexible, có thể chính xác hơn

### **Evaluation Metrics**

- **R² Score**: Phần trăm variance được model giải thích (0-1, gần 1 tốt)
- **MAE**: Sai số tuyệt đối trung bình (VND)
- **RMSE**: Căn bậc 2 MSE (phạt lỗi lớn hơn)
- **Feature Importance**: Xem feature nào ảnh hưởng tới giá

---

## 📊 Insights Dự Kiến

### **Về Giá Tiền**

- 💰 Trung bình: 500-800 triệu VND
- 📈 Phân phối gần chuẩn (normal distribution)
- 🚨 Có outliers: xe hạng luxury (>1 tỷ VND)

### **Về Hãng Xe**

- 🥇 Toyota chiếm 30%+ (bền, ít hỏng, giữ giá)
- 🥈 Kia, Hyundai, Honda theo sau
- 🌍 Hãng Châu Á chiếm ưu thế

### **Về Số km & Giá**

- 📉 **Negative correlation**: km cao → giá thấp
- 🚙 Xe cao cấp thường có km thấp (ít dùng)

### **Về Location**

- 📍 TP.HCM, Hà Nội chiếm 60%+ thị trường
- 🏪 Xe tập trung ở thành phố lớn

### **Model Performance Dự Kiến**

- **Best R²**: ~0.75-0.85 (70-85% variance explained)
- **Best MAE**: ~100-200 triệu VND
- **Best RMSE**: ~150-250 triệu VND

---

## 🚀 Cách Sử Dụng

### **Startup nhanh (5 phút)**

```bash
# Chỉ chạy thử với phase 1
1. Mở 1_Data_Visualization/01_data_loading_and_cleaning.ipynb
   Run All → Xem dữ liệu sạch

2. Mở 1_Data_Visualization/03_distribution_analysis.ipynb
   Run All → Xem 10+ biểu đồ
```

### **Chạy toàn bộ pipeline (30-60 phút)**

```bash
# Phase 1: Data Visualization
1_Data_Visualization/01_data_loading_and_cleaning.ipynb   → Run All
1_Data_Visualization/02_exploratory_analysis.ipynb        → Run All
1_Data_Visualization/03_distribution_analysis.ipynb       → Run All

# Phase 2: Model Training
2_Model_Training/01_data_preprocessing.ipynb              → Run All
2_Model_Training/02_model_training.ipynb                  → Run All
2_Model_Training/03_model_evaluation.ipynb                → Run All
```

### **Tuning hyperparameters**

- **Ridge alpha:** Sửa trong `02_model_training.ipynb` cell "Ridge"
- **SVR kernel:** Chọn 'rbf', 'linear', 'poly'
- **Test size:** Sửa `test_size` trong `01_data_preprocessing.ipynb`

---

## 📦 Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn scipy
```

**Version:**

- pandas >= 1.3.0
- numpy >= 1.20.0
- scikit-learn >= 0.24.0
- matplotlib >= 3.3.0
- seaborn >= 0.11.0

---

## 🎯 Ưu Điểm Của Cấu Trúc Mới

| Khía Cạnh          | Trước               | Sau                  |
| ------------------ | ------------------- | -------------------- |
| **Số files**       | 2 notebook khổng lồ | 6 notebook rõ ràng   |
| **Dòng code/file** | 200+ lines          | 80-120 lines         |
| **Dễ đọc**         | ❌ Hỗn loạn         | ✅ Tuần tự logic     |
| **Tái sử dụng**    | ❌ Khó              | ✅ Dễ copy-paste     |
| **Debugging**      | ❌ Phức tạp         | ✅ Từng bước rõ ràng |
| **Collaboration**  | ❌ Khó merge        | ✅ Dễ phân công      |
| **Documentation**  | ❌ Ít               | ✅ README chi tiết   |

---

## 📝 Ghi Chú Quan Trọng

1. **File gốc vẫn lưu:** `Model.ipynb` & `Trực quan .ipynb` giữ nguyên để tham khảo
2. **Tất cả outputs lưu tại:** Mỗi folder có file `.csv` và `.png` của riêng mình
3. **Path relativistic:** Các notebooks tham khảo nhau bằng relative path (`../`)
4. **Reproducibility:** Dùng `random_state=42` để kết quả giống nhau mỗi lần
5. **Scalability:** Dễ thêm mô hình mới, features mới, hoặc tuning khác

---

## 🔄 Workflow Khuyến Nghị

### **Khi bắt đầu dự án:**

```
1. Chạy Phase 1 → Hiểu dữ liệu
2. Chạy Phase 2 → Xây dựng models
3. Chọn best model → Deploy/Report
```

### **Khi muốn cải thiện:**

```
1. Thêm features mới → Sửa 02_exploratory_analysis.ipynb
2. Thử mô hình khác → Sửa 02_model_training.ipynb
3. Tuning hyperparameters → Lặp lại bước 2 & 3
4. Compare → Xem results trong 03_model_evaluation.ipynb
```

### **Khi muốn present:**

```
1. Lấy biểu đồ từ 1_Data_Visualization/*.png
2. Lấy metrics từ 2_Model_Training/model_metrics.csv
3. Lấy feature importance từ 2_Model_Training/feature_importance.csv
4. Viết report & slides
```

---

## 🤝 Hướng Dẫn Cho Người Khác

### **Chỉ cần thấy biểu đồ?**

→ Xem thư mục `1_Data_Visualization/` → Chạy notebook 3 → Xem `.png` files

### **Chỉ cần model để dự đoán?**

→ Chạy toàn bộ phase 2 → Load `model_*.pkl` → Dùng để predict

### **Muốn hiểu từng bước?**

→ Đọc README mỗi folder → Chạy từng notebook → Xem outputs

### **Muốn modify/extend?**

→ Xem code + comments → Chỉnh sửa → Test → Commit

---

## 📞 Troubleshooting

| Lỗi                 | Nguyên Nhân          | Giải Pháp                       |
| ------------------- | -------------------- | ------------------------------- |
| `FileNotFoundError` | Path sai             | Check path, copy file đúng chỗ  |
| `KeyError`          | Column không tồn tại | Chạy notebook trước đó trước    |
| `MemoryError`       | Data quá lớn         | Giảm data, optimize code        |
| `NaN predictions`   | Mô hình diverged     | Tune hyperparameters, scale lại |

---

## 📚 Tham Khảo Thêm

- **Scikit-learn docs:** https://scikit-learn.org/
- **Pandas docs:** https://pandas.pydata.org/
- **Seaborn examples:** https://seaborn.pydata.org/examples.html
- **Regression metrics:** https://en.wikipedia.org/wiki/Regression_validation

---

## ✅ Checklist Hoàn Thành

- [x] Chia tách 2 notebook thành 6 notebook nhỏ
- [x] Viết README cho mỗi folder
- [x] Code có comments rõ ràng
- [x] All outputs organized
- [x] Documentative & easy to understand
- [x] Ready for production/sharing

---

**Status:** ✅ Refactoring Complete  
**Last Updated:** 2026-05-29  
**Version:** 1.0

---

**Questions?** Xem README chi tiết trong từng folder!
