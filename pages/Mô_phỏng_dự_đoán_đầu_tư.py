import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import streamlit as st
import streamlit.components.v1 as components
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

st.set_page_config(page_title="Mô phỏng dự đoán đầu tư - UNCUTJEM", layout="wide", page_icon="🌺")
st.logo("assets/image/background-removed.png")

if st.button("← Quay lại"):
    st.switch_page("Trang_chủ.py")

left, right = st.columns([1, 15], vertical_alignment="center")
with left:
    st.image("assets/image/background-removed.png", width=200)
with right:
    st.title("♡ UNCUTJEM ♡")

st.header("Mô phỏng dự đoán đầu tư")

st.write("### Mục tiêu:")
st.write("""
- Nhập chi phí mặt bằng.
- Nhập ngân sách quảng cáo.
- Nhập các thông số kinh doanh.
- Dự đoán doanh thu bằng Machine Learning.
""")

# Đọc file
st.subheader("1. Đọc file")

@st.cache_data
def load_data():
    du_lieu_dau_tu = pd.read_csv("data/main_data/du_lieu_dau_tu.csv")
    return du_lieu_dau_tu

du_lieu_dau_tu = load_data()
st.write("#### Dữ liệu đầu tư:")

st.dataframe(du_lieu_dau_tu, use_container_width=True)

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Khám phá dữ liệu
st.subheader("2. Khám phá dữ liệu")

st.write("#### 2.1 Kiểm tra số dòng, số cột và giá trị thiếu")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Số dòng:", len(du_lieu_dau_tu))

with col2:
    st.metric("Số cột:", len(du_lieu_dau_tu.columns))

with col3:
    st.metric(
        "Giá trị thiếu",
        int(du_lieu_dau_tu.isnull().sum().sum())
    )

st.write("#### 2.2 Thông tin kiểu dữ liệu và thống kê mô tả")

with st.expander("Thông tin kiểu dữ liệu"):
    thong_tin = pd.DataFrame({
        "Kiểu dữ liệu": du_lieu_dau_tu.dtypes.astype(str),
        "Giá trị thiếu": du_lieu_dau_tu.isnull().sum(),
        "Giá trị duy nhất": du_lieu_dau_tu.nunique()
    })

    st.dataframe(thong_tin, use_container_width=True)

with st.expander("Thống kê mô tả"):
    st.dataframe(
        du_lieu_dau_tu.describe(),
        use_container_width=True
    )

st.write(
    "Số dòng dữ liệu trùng lặp:",
    int(du_lieu_dau_tu.duplicated().sum())
)

#Tiền xử lý
# Chuyển đổi Datestamp sang datetime
du_lieu_dau_tu['Datestamp (MM/YYYY)'] = pd.to_datetime(
    du_lieu_dau_tu['Datestamp (MM/YYYY)'],
    format="%m/%Y",
    errors="coerce"
)

du_lieu_dau_tu = du_lieu_dau_tu.sort_values(
    by="Datestamp (MM/YYYY)"
).reset_index(drop=True)

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Trực quan hóa doanh thu và các khoản chi phí
st.subheader("3. Trực quan hóa/Phân tích phân phối dữ liệu")
st.write("#### 3.1 Histogram doanh thu")

fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(
    data=du_lieu_dau_tu,
    x="Revenue/Sales (₫)",
    bins=8,
    kde=True,
    color="pink",
    ax=ax
)

ax.set_title("Phân bổ doanh thu", fontweight="bold")
ax.set_ylabel("Doanh thu (₫)")
ax.set_xlabel("Tần suất xuất hiện")

st.pyplot(fig)
plt.close(fig)

st.write("""### **Nhận xét:**

- **Mức độ tập trung:** Doanh thu chủ yếu nằm trong khoảng 279–536 triệu đồng (13/23 tháng), nhóm doanh thu cao 830–910 triệu đồng chiếm 5/23 tháng.
- **Khoảng phổ biến nhất:** 440–515 triệu đồng, xuất hiện nhiều nhất với 7 tháng.
- **Dạng phân phối:** Lệch phải và có xu hướng đa đỉnh. Doanh thu trung bình (563 triệu đồng) cao hơn trung vị (486,6 triệu đồng) do một số tháng có doanh thu đột biến.

### **Kết luận:**

Doanh thu chủ yếu tập trung ở mức trung bình, khoảng 210–540 triệu đồng. Một số tháng có doanh thu cao trên 760 triệu đồng làm phân phối lệch phải và kéo giá trị trung bình lên cao hơn trung vị.""")

st.write("#### 3.2 Histogram chi phí")

cac_khoan_chi_phi = [
    "Rent Cost (₫)",
    "Advertising Budget (₫)",
    "Product Cost (₫)",
    "Marketing Cost (₫)",
    "Other Business Costs (₫)"
]

for chi_phi in cac_khoan_chi_phi:
    fig, ax = plt.subplots(figsize=(9, 4))

    sns.histplot(
        data=du_lieu_dau_tu,
        x=chi_phi,
        bins=8,
        kde=True,
        color="pink",
        ax=ax
    )

    ax.set_title(f"Phân bổ {chi_phi}", fontweight="bold")
    ax.set_ylabel(chi_phi)
    ax.set_xlabel("Tần suất xuất hiện (số lượng)")

    st.pyplot(fig)
    plt.close(fig)

st.write("""### **Nhận xét:**

- **Chi phí biến động lớn:** Marketing Cost dao động từ 11,03–98,23 triệu đồng, trong khi Advertising Budget dao động từ 100.000–600.000 đồng.
- **Chi phí ổn định:** Rent Cost ổn định nhất, chỉ dao động 3 triệu đồng giữa hai mức 25 và 28 triệu đồng. Product Cost tập trung chủ yếu trong khoảng 400.000–1.000.000 đồng (20/23 tháng).
- **Giá trị bất thường:** Sau khi làm sạch dữ liệu, các nhóm chi phí không còn xuất hiện outlier đáng kể, đặc biệt Product Cost đã có phân phối liên tục và ổn định hơn.

### **Kết luận:**

Cơ cấu chi phí có sự phân hóa rõ rệt: Rent Cost ổn định nhất, Product Cost tập trung quanh vùng giá trị trung tâm, trong khi Marketing Cost và Advertising Budget có biên độ biến động lớn, linh hoạt theo từng tháng kinh doanh.""")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Phân tích xu hướng doanh thu
st.header("4. Xu hướng doanh thu")
st.write("#### 4.1. Doanh thu theo thời gian")

fig, ax = plt.subplots(figsize=(14, 6))

ax.plot(
    du_lieu_dau_tu["Datestamp (MM/YYYY)"],
    du_lieu_dau_tu["Revenue/Sales (₫)"],
    marker="o",
    linewidth=2,
    color="tab:pink"
)

ax.set_title("Xu hướng doanh thu (2025 - 2026)", fontweight="bold")
ax.set_xlabel("Tháng/Năm")
ax.set_ylabel("Doanh thu (₫)")

ax.yaxis.set_major_formatter(
    ticker.FuncFormatter(
        lambda x, _: f"{x/1e6:.0f}M"
    )
)

ax.grid(True, linestyle="--", alpha=0.5)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.write("#### 4.2. Doanh thu cao nhất và thấp nhất")

doanh_thu_cao_nhat = du_lieu_dau_tu.loc[
    du_lieu_dau_tu["Revenue/Sales (₫)"].idxmax()
]

doanh_thu_thap_nhat = du_lieu_dau_tu.loc[
    du_lieu_dau_tu["Revenue/Sales (₫)"].idxmin()
]

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Doanh thu cao nhất:",
        f"{doanh_thu_cao_nhat['Revenue/Sales (₫)']:,.0f} ₫"
    )

    st.write(
        "Tháng:",
        doanh_thu_cao_nhat['Datestamp (MM/YYYY)'].strftime("%m/%Y")
    )

with col2:
    st.metric(
        "Doanh thu thấp nhất:",
        f"{doanh_thu_thap_nhat['Revenue/Sales (₫)']:,.0f} ₫"
    )

    st.write(
        "Tháng:",
        doanh_thu_thap_nhat['Datestamp (MM/YYYY)'].strftime("%m/%Y")
    )

st.write("""### **Nhận xét (Business Insights):**
- **Doanh thu:** Cao nhất 909,9 triệu (04/2025), thấp nhất 279,3 triệu (09/2025).
- **Xu hướng:** Doanh thu biến động mạnh, năm 2026 có mức trung bình cao hơn 2025.
- **Tương quan:** Marketing Cost tương quan thuận rất mạnh với doanh thu (0,91), Advertising Budget ở mức trung bình (0,51).
- **Ổn định:** Chênh lệch doanh thu cao nhất và thấp nhất đạt 630,6 triệu VNĐ.

**Đề xuất:**
- Duy trì ngân sách Marketing ổn định.
- Chủ động kế hoạch hàng tồn kho, nhân sự và dòng tiền.
- Ưu tiên các kênh có ROI cao.

**Kết luận:**
Doanh thu biến động mạnh và có tương quan chặt chẽ với Marketing Cost. Doanh nghiệp cần tối ưu ngân sách và hiệu quả các kênh để duy trì tăng trưởng bền vững.""")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Tương quan
st.header("5. Ma trận tương quan")
st.write("#### 5.1. Tìm ma trận tương quan")

du_lieu_so = du_lieu_dau_tu.select_dtypes(
    include=["number"]
)

ma_tran_tuong_quan = du_lieu_so.corr(
    method="pearson"
)

st.dataframe(
    ma_tran_tuong_quan.round(3),
    use_container_width=True
)

# Vẽ heatmap
st.write("#### 5.2. Vẽ heatmap")

fig, ax = plt.subplots(figsize=(12, 9))

sns.heatmap(
    ma_tran_tuong_quan,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidth=0.5,
    center=0,
    ax=ax
)

ax.set_title("Tương quan", fontweight="bold")
st.pyplot(fig)
plt.close(fig)

# Các khoản chi phí nào có mối tương quan với doanh thu
st.write("#### 5.3. Tương quan với doanh thu")
tuong_quan_doanh_thu = (
    ma_tran_tuong_quan["Revenue/Sales (₫)"]
    .drop("Revenue/Sales (₫)")
    .sort_values(
        ascending=False,
        key=abs
    )
)

st.dataframe(
    tuong_quan_doanh_thu.to_frame(
        name="Hệ số tương quan"
    ),
    use_container_width=True
)

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Huấn luyện mô hình hồi quy
# Xác định biến
st.header("6. Huấn luyện mô hình hồi quy")

doc_lap = [
    "Rent Cost (₫)",
    "Advertising Budget (₫)",
    "Product Cost (₫)",
    "Marketing Cost (₫)",
    "Other Business Costs (₫)"
]

phu_thuoc = "Revenue/Sales (₫)"

X = du_lieu_dau_tu[doc_lap]
y = du_lieu_dau_tu[phu_thuoc]

st.write("Biến độc lập:")
st.write(doc_lap)

st.write("Biến phụ thuộc:")
st.write(phu_thuoc)

# Chia tập huấn luyện - đánh giá
st.write("#### 6.1. Chia tập Train - Test")
split_index = int(len(du_lieu_dau_tu) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

col1. col2 = st.columns(2)

with col1:
    st.metric("Dữ liệu huấn luyện:", len(X_train))

with col2:
    st.metric("Dữ liệu đánh giá:", len(X_test))

st.write("##### Thời gian huấn luyện:")
st.write(
    du_lieu_dau_tu.loc[
        X_train.index, "Datestamp (MM/YYYY)"
    ].min().strftime("%m/%Y"),
    "đến",
    du_lieu_dau_tu.loc[
        X_train.index, "Datestamp (MM/YYYY)"
    ].max().strftime("%m/%Y")
)

st.write("##### Thời gian đánh giá:")
st.write(
    du_lieu_dau_tu.loc[
        X_test.index, "Datestamp (MM/YYYY)"
    ].min().strftime("%m/%Y"),
    "đến",
    du_lieu_dau_tu.loc[
        X_test.index, "Datestamp (MM/YYYY)"
    ].max().strftime("%m/%Y")
)

# Huấn luyện mô hình
st.write("#### 6.2. Huấn luyện")

hoi_quy_tuyen_tinh = LinearRegression()

hoi_quy_tuyen_tinh.fit(
    X_train,
    y_train
)

y_pred = hoi_quy_tuyen_tinh.predict(X_test)

st.success("Huấn luyện mô hình thành công!")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Đánh giá mô hình
# Sai số và R²
st.header("7. Đánh giá mô hình")
st.write("#### 7.1. Phân tích sai số và R²")

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

col1, col2, col3, col4 = st.columns([2,3.33,2.15,1])
with col1:
    st.metric("MAE (Sai số tuyệt đối trung bình):", f"{mae:,.2f} ₫")
with col2:
    st.metric("MSE (Sai số bình phương trung bình):", f"{mse:,.2f}")
with col3:
    st.metric("RMSE (Sai số bình phương trung bình gốc):", f"{rmse:,.2f} ₫")
with col4:
    st.metric("R² (Hệ số xác định):", f"{r2:,.2f}")

st.write("#### 7.2. So sánh thực tế và dự đoán")
so_sanh = pd.DataFrame({
    "Ngày": du_lieu_dau_tu.loc[
        X_test.index, "Datestamp (MM/YYYY)"
    ].dt.strftime("%m/%Y"),

    "Doanh thu thực tế": y_test.values,

    "Doanh thu dự đoán": y_pred,

    "Sai số": y_test.values - y_pred
})

st.write("Bảng so sánh thực tế và dự đoán:")

st.dataframe(
    so_sanh,
    use_container_width=True
)

# Hệ số hồi quy và hệ số chặn
st.write("#### 7.3. Hệ số hồi quy và hệ số chặn")
coefficients = pd.DataFrame({
    "Biến độc lập": doc_lap,
    "Hệ số hồi quy": hoi_quy_tuyen_tinh.coef_
})

st.write("Hệ số hồi quy:")
st.dataframe(
    coefficients,
    use_container_width=True
)

st.write(
    "Hệ số chặn:",
    f"{hoi_quy_tuyen_tinh.intercept_:,.2f}"
)

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Trực quan hóa kết quả
# Vẽ biểu đồ thực tế và dự đoán
st.header("8. Trực quan hóa kết quả")
st.write("#### 8.1. Vẽ biểu đồ thực tế và dự đoán")
fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    so_sanh["Ngày"],
    so_sanh["Doanh thu thực tế"],
    marker="o",
    label="Doanh thu thực tế"
)

ax.plot(
    so_sanh["Ngày"],
    so_sanh["Doanh thu dự đoán"],
    marker="s",
    label="Doanh thu dự đoán"
)

ax.set_title("Doanh thu thực tế và dự đoán", fontweight="bold")
ax.set_xlabel("Tháng")
ax.set_ylabel("Doanh thu (₫)")

ax.legend()
ax.grid(alpha=0.3)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# Vẽ biểu đồ chênh lệch
st.write("#### 8.2. Vẽ biểu đồ chênh lệch")
residuals = y_test.values - y_pred

fig, ax = plt.subplots(figsize=(10, 5))

ax.scatter(
    y_pred,
    residuals,
    alpha=0.8
)

ax.axhline(
    y=0,
    color="red",
    linestyle="--"
)

ax.set_title("Biểu đồ chênh lệch", fontweight="bold")
ax.set_xlabel("Doanh thu dự đoán (₫)")
ax.set_ylabel("Phần dư (₫)")

ax.grid(alpha=0.3)

st.pyplot(fig)
plt.close(fig)

# Vẽ biểu đồ Scatterplot
st.write("#### 8.3. Vẽ biểu đồ Scatterplot hồi quy")
fig, axes = plt.subplots(2, 3, figsize=(18, 10))

for i, bien in enumerate(doc_lap):

    ax = axes[i // 3, i % 3]

    sns.regplot(
        data=du_lieu_dau_tu,
        x=bien,
        y=phu_thuoc,
        ax=ax,
        scatter_kws={"alpha": 0.7},
        line_kws={"color": "red"}
    )

    ax.set_title(f"{bien} vs Doanh thu")
    ax.set_xlabel(bien)
    ax.set_ylabel("Doanh thu (₫)")

axes[1, 2].axis("off")

plt.suptitle(
    "Nguồn kinh phí so sánh với Doanh thu",
    fontsize=16
)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.write("""### **Nhận xét:**

- **Tương quan:** Marketing Cost có tương quan mạnh nhất với doanh thu (0,91); Advertising Budget ở mức trung bình (0,51). Các chi phí còn lại có tương quan yếu (0,25–0,34).
- **Mô hình:** \\(R^2 = 0,78\\), giải thích được 78% biến động doanh thu trên tập kiểm thử.
- **Sai số:** MAE ≈ 56,14 triệu VNĐ. Tháng 09/2026 có sai số lớn nhất (+144,07 triệu VNĐ).

### **Đề xuất:**

- Loại bỏ hoặc đánh giá lại các biến ít tương quan như Rent Cost.
- Bổ sung biến thời gian và độ trễ (Lag features) để cải thiện dự đoán.

### **Kết luận:**

Marketing Cost là yếu tố có mối liên hệ mạnh nhất với doanh thu. Mô hình đạt mức dự đoán khá tốt (\\(R^2 = 0,78\\)), nhưng cần tối ưu biến đầu vào và bổ sung yếu tố thời gian để nâng cao độ chính xác.""")

# Phân tích doanh thu trung bình
# Mục tiêu: Xác định trung bình mỗi tháng doanh nghiệp thu được bao nhiêu doanh thu.
# Tính tổng chi phí
tong_chi_phi = du_lieu_dau_tu[cac_khoan_chi_phi].sum(axis=1)

# Tính lợi nhuận ước tính
loi_nhuan = (
    du_lieu_dau_tu["Revenue/Sales (₫)"]
    - tong_chi_phi
)

# Tính doanh thu và lợi nhuận trung bình
doanh_thu_trung_binh = (
    du_lieu_dau_tu["Revenue/Sales (₫)"].mean()
)

chi_phi_trung_binh = tong_chi_phi.mean()

loi_nhuan_trung_binh = loi_nhuan.mean()

# Tính tỷ suất lợi nhuận ước tính
ty_suat_loi_nhuan = (
    loi_nhuan.sum()
    / du_lieu_dau_tu["Revenue/Sales (₫)"].sum()
    * 100
)

# Tính tốc độ tăng trưởng doanh thu
doanh_thu_dau = du_lieu_dau_tu[
    "Revenue/Sales (₫)"
].iloc[0]

doanh_thu_cuoi = du_lieu_dau_tu[
    "Revenue/Sales (₫)"
].iloc[-1]

if doanh_thu_dau != 0:
    tang_truong_doanh_thu = (
        (doanh_thu_cuoi - doanh_thu_dau)
        / doanh_thu_dau
        * 100
    )
else:
    tang_truong_doanh_thu = None

# Đánh giá hiệu quả chi phí marketing
tong_doanh_thu = du_lieu_dau_tu[
    "Revenue/Sales (₫)"
].sum()
tong_marketing = du_lieu_dau_tu[
    "Marketing Cost (₫)"
].sum()

if tong_marketing > 0:
    hieu_qua_marketing = (
        tong_doanh_thu / tong_marketing
    )
else:
    hieu_qua_marketing = None

# Tổng hợp kết quả dự đoán Linear Regression
ket_qua_mo_hinh = {
    "MAE": mae,
    "MSE": mse,
    "RMSE": rmse,
    "R²": r2
}

# Đã tính xong!
st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.header("9. Đánh giá đầu tư")
st.write(
    "Đánh giá tổng quan tình hình kinh doanh "
    "và tiềm năng đầu tư dựa trên dữ liệu."
)
st.write("#### 9.1. Doanh thu, chi phí và lợi nhuận trung bình")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Doanh thu trung bình:",
        f"{doanh_thu_trung_binh:,.0f} ₫"
    )
with col2:
    st.metric(
        "Chí phí trung bình:",
        f"{chi_phi_trung_binh:,.0f} ₫"
    )
with col3:
    st.metric(
        "Lợi nhuận ước tính:",
        f"{loi_nhuan_trung_binh:,.0f} ₫"
    )

st.write("#### 9.2. Tỷ suất lợi nhuận và tăng trưởng")
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Tỷ suất lợi nhuận ước tính:",
        f"{ty_suat_loi_nhuan:.2f}%"
    )

with col2:
    if tang_truong_doanh_thu is not None:
        st.metric(
            "Tăng trưởng doanh thu:",
            f"{tang_truong_doanh_thu:.2f}%"
        )
    else:
        st.metric("Tăng trưởng doanh thu", "N/A")

st.write("#### 9.3. Hiệu quả chi phí Marketing")
if hieu_qua_marketing is not None:
    st.metric(
        "Doanh thu / Chi phí Marketing",
        f"{hieu_qua_marketing:.2f} lần"
    )
else:
    st.warning("Không đủ dữ liệu để tính hiệu quả Marketing.")

st.write("#### 9.4. Kết quả dự đoán hồi quy")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("MAE", f"{mae:,.2f} ₫")

with col2:
    st.metric("RMSE", f"{rmse:,.2f} ₫")

with col3:
    st.metric("R²", f"{r2:,.2f} ₫")

st.write("#### 9.5. Đánh giá tiềm năng đầu tư")
if tang_truong_doanh_thu is None:
    st.warning(
        "Chưa đủ dữ liệu để đánh giá tăng trưởng doanh thu, nên chưa cần đầu tư vội."
    )

elif loi_nhuan.sum() <= 0:
    st.error(
        "Cần xem xét lại hiệu quả hoạt động và cơ cấu chi phí."
    )

elif tang_truong_doanh_thu > 0:
    st.success(
        "Các chỉ số doanh thu và lợi nhuận đang cho thấy tín hiệu tích cực."
    )

else:
    st.warning(
        "Doanh nghiệp có lợi nhuận ước tính dương nhưng doanh thu đang giảm. Cần theo dõi thêm."
    )

st.write("#### 9.6. Nhận xét về mô hình")
if r2 < 0:
    st.warning(
        "Mô hình có khả năng dự đoán kém hơn một dự đoán cơ sở sử dụng giá trị trung bình."
    )

elif r2 < 0.5:
    st.info(
        "Mô hình còn hạn chế trong việc giải thích biến động doanh thu."
    )

else:
    st.info(
        "Mô hình có khả năng giải thích biến động doanh thu trên tập kiểm tra tương đối khả quan. Cần đánh giá thêm với dữ liệu mới."
    )

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.write(""" ### **Nhận xét:**

- **Hiệu quả tài chính:** Doanh thu trung bình 559,1 triệu/tháng, lợi nhuận ước tính 472,13 triệu/tháng, tỷ suất lợi nhuận 84,45%.
- **Marketing:** Hiệu quả tạo doanh thu đạt 13,07 lần chi phí Marketing, tương quan mạnh (r = 0,91), nhưng doanh thu còn biến động lớn.
- **Dự đoán:** Mô hình đạt \\(R^2 = 0,78\\), MAE = 56,14 triệu VNĐ, có tiềm năng hỗ trợ dự báo nhưng cần cải thiện.

### **Kết luận & Khuyến nghị đầu tư:**

Dự án có tiềm năng sinh lời và mở rộng quy mô, nhưng còn phụ thuộc lớn vào Marketing và chưa đảm bảo doanh thu ổn định.

- **Giải ngân:** Phân bổ vốn theo từng giai đoạn, dựa trên ROI.
- **Dự phòng:** Duy trì quỹ dự phòng 2–3 tháng chi phí cố định.
- **Kiểm soát:** Xác minh Product Cost để đảm bảo tỷ suất lợi nhuận phản ánh đúng thực tế.
""")

st.divider()

# Chèn âm thanh
st.audio("assets/audio/Map Day (Tomodachi Life Frutiger Aero Bitcrushed Old Speaker Lofi Mix).mp3", format="Audio/mp3", loop=True, autoplay=True)

st.markdown(
    """
    <style>
        audio {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Chỉnh âm lượng âm thanh
volume_level = 0.2
components.html(
    f"""
    <script>
        var audios = window.parent.document.getElementsByTagName('audio');
        for (var i = 0; i < audios.length; i++) {{
            audios[i].volume = {volume_level};
        }}
    </script>
    """,
    height=0,
)

# Chân trang
st.markdown(
    """
    <style>
    [data-testid="stCaptionContainer"] {
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Thông tin dự án
st.sidebar.write("""
#### Thông tin dự án:
- Người thực hiện: Đặng Kim Ngân
- Học lớp: PT - CSA03
- Mô hình: Local brand bền vững + giá cả hợp lý + trendy
""")

# Nội dung mục tiêu trong sidebar
st.sidebar.write(""" 
#### Mục tiêu:
- Báo cáo phân tích theo mùa: Cập nhật biến động thị trường, nhận diện xu hướng và cơ hội qua từng giai đoạn.
- Mô hình dự đoán đầu tư: Các công cụ định lượng từ dữ liệu thực tế giúp đánh giá rủi ro và tìm điểm sáng tiềm năng.
- Lộ trình kế hoạch startup: Chiến lược hoàn chỉnh từ mô hình kinh doanh, tài chính đến các bước triển khai thực tế.
""")

st.caption("UNCUTJEM | Trang chủ | 2026")
st.caption("© 2026 Sally Dang. All rights reserved.")
