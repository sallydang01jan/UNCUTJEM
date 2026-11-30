# UNCUTJEM: Phân Tích Dữ Liệu & Dự Đoán Doanh Thu Startup

Ứng dụng web tương tác được xây dựng bằng **Streamlit** nhằm phân tích các yếu tố ảnh hưởng đến doanh thu (chi phí marketing, quảng cáo, mặt bằng, giá hàng, yếu tố mùa vụ) và ứng dụng mô hình Học máy (Machine Learning) để dự đoán doanh thu, hỗ trợ lập kế hoạch đầu tư cho Startup.

---

## ✨ Tính năng chính

* **Phân tích dữ liệu trực quan (EDA):** Khám phá mối tương quan giữa doanh thu với các loại chi phí vận hành thông qua hệ thống biểu đồ trực quan.
* **Phân tích theo mùa vụ (`Phân_tích_mùa.py`):** Đánh giá biến động doanh thu theo thời gian và các giai đoạn cao điểm/thấp điểm.
* **Mô phỏng & Dự đoán đầu tư (`Mô_phỏng_dự_đoán_đầu_tư.py`):** Sử dụng mô hình hồi quy đã huấn luyện (`revenue_predictor.pkl`) để ước tính doanh thu kỳ vọng dựa trên ngân sách đầu tư giả định.
* **Kế hoạch Startup (`Kế_hoạch_Startup.py`):** Tổng hợp thông tin, đề xuất chiến lược phân bổ nguồn lực và định hướng phát triển.

---

## 📁 Cấu trúc thư mục

```text
DuAnCuoiKhoa_CSA/
├── app.py                              # Trang chủ khởi chạy ứng dụng Streamlit
├── requirements.txt                    # Danh sách các thư viện Python cần thiết
├── run.bat                             # Script chạy nhanh ứng dụng trên Windows
├── README.md                           # Tài liệu hướng dẫn dự án
├── pages/                              # Các trang chức năng của ứng dụng
│   ├── Kế_hoạch_Startup.py
│   ├── Mô_phỏng_dự_đoán_đầu_tư.py
│   └── Phân_tích_mùa.py
├── utils/                              # Các module xử lý dữ liệu và dự đoán
│   ├── data_loader.py                  # Hàm tải và tiền xử lý dữ liệu
│   └── du_doan.py                      # Hàm nạp mô hình và thực hiện dự đoán
├── models/                             # Lưu trữ mô hình đã huấn luyện
│   └── revenue_predictor.pkl
├── notebook/                           # Jupyter Notebook thử nghiệm và huấn luyện mô hình
│   └── experiment.ipynb
├── figures/                            # Hình ảnh biểu đồ phân tích và đánh giá mô hình
├── fonts/                              # Font chữ tùy chỉnh cho giao diện/biểu đồ
│   └── Inter-Medium.otf
└── .gitignore                          # Cấu hình bỏ qua file không cần thiết khi đẩy lên Git
```

---

## 🛠️ Công nghệ sử dụng

* **Ngôn ngữ:** Python 3
* **Giao diện Web:** Streamlit
* **Xử lý & Phân tích dữ liệu:** Pandas, NumPy
* **Trực quan hóa:** Matplotlib, Seaborn
* **Học máy (Machine Learning):** Scikit-learn, Joblib

---

## 🚀 Hướng dẫn cài đặt và chạy ứng dụng

### Cách 1: Chạy nhanh trên Windows
Nhấp đúp vào file `run.bat` hoặc chạy lệnh sau trong Command Prompt / Terminal:
```bash
run.bat
```

### Cách 2: Cài đặt thủ công

1. **Clone dự án về máy:**
   ```bash
   git clone <đường-dẫn-repository-của-bạn>
   cd DuAnCuoiKhoa_CSA
   ```

2. **Tạo và kích hoạt môi trường ảo (khuyên dùng):**
   ```bash
   python -m venv .venv
   # Trên Windows:
   .venv\Scripts\activate
   # Trên macOS/Linux:
   source .venv/bin/activate
   ```

3. **Cài đặt các thư viện phụ thuộc:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Khởi chạy ứng dụng Streamlit:**
   ```bash
   streamlit run app.py
   ```
   Sau khi chạy, trình duyệt sẽ tự động mở ứng dụng tại địa chỉ `http://localhost:8501`.
