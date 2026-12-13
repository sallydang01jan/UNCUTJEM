import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Phân tích mùa vụ - UNCUTJEM", layout="wide", page_icon="🌺")
st.logo("assets/image/background-removed.png")

if st.button("← Quay lại"):
    st.switch_page("Trang_chủ.py")

left, right = st.columns([1, 15], vertical_alignment="center")
with left:
    st.image("assets/image/background-removed.png", width=200)
with right:
    st.title("♡ UNCUTJEM ♡")

st.header("Phân tích mùa")

st.write("### Mục tiêu:")
st.markdown("""
- Phân tích xu hướng Xuân/Hè.
- So sánh với Thu/Đông.
- Biểu đồ doanh thu và xu hướng thời trang.
""")

# Đọc file
st.subheader("1. Đọc file")
@st.cache_data
def load_data():
    du_lieu = pd.read_csv("data/main_data/fashion_data_2020_2025.csv")
    return du_lieu

du_lieu = load_data()
st.write("#### Dữ liệu:")

st.dataframe(du_lieu, use_container_width=True)

# Chuyển đổi 1 vài kiểu dữ liệu sang dạng số
du_lieu["month_of_sale"] = pd.to_numeric(
    du_lieu["month_of_sale"],
    errors="coerce"
)

du_lieu["price"] = pd.to_numeric(
    du_lieu["price"],
    errors="coerce"
)

du_lieu["sales_count"] = pd.to_numeric(
    du_lieu["sales_count"],
    errors="coerce"
)

du_lieu["year_of_sale"] = pd.to_numeric(
    du_lieu["year_of_sale"],
    errors="coerce"
)

# Bỏ dữ liệu thiếu
du_lieu = du_lieu.dropna(
    subset=[
        "month_of_sale",
        "price",
        "sales_count",
        "year_of_sale"
    ]
).copy()

# Tính tổng doanh thu
du_lieu["revenue"] = (
    du_lieu["price"] * du_lieu["sales_count"]
)

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.subheader("2. Bộ lọc dữ liệu")
st.write("Lựa chọn dữ liệu để phân tích.")

# Lọc theo năm
danh_sach_nam = sorted(
    du_lieu["year_of_sale"].unique()
)

nam_duoc_chon = st.multiselect(
    "Chọn năm",
    danh_sach_nam,
    default=danh_sach_nam
)

# Lọc theo danh mục
danh_sach_danh_muc = sorted(
    du_lieu["category"].dropna().unique()
)

danh_muc_duoc_chon = st.multiselect(
    "Chọn danh mục sản phẩm",
    danh_sach_danh_muc,
    default=danh_sach_danh_muc
)

# Áp dụng bộ lọc
du_lieu = du_lieu[
    (du_lieu["year_of_sale"].isin(nam_duoc_chon))
    & (du_lieu["category"].isin(danh_muc_duoc_chon))
].copy()

if du_lieu.empty:
    st.warning("Không có dữ liệu phù hợp với bộ lọc.")
    st.stop()

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Tổng quan dữ liệu
st.subheader("3. Tổng quan dữ liệu")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Tổng số bản ghi:",
    f"{len(du_lieu):,}"
)
col2.metric(
    "Tổng số sản phẩm:",
    f"{du_lieu['product_id'].nunique():,}"
)

col3.metric(
    "Tổng doanh thu:",
    f"${du_lieu['revenue'].sum():,.2f}"
)

with st.expander("Xem bảng dữ liệu"):
    st.dataframe(
        du_lieu,
        use_container_width=True
    )

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# So sánh doanh thu và doanh số theo mùa
st.subheader("4. So sánh doanh thu và doanh số theo mùa")
# Xuân - Hè
xuan_he = du_lieu[
    du_lieu["month_of_sale"].isin(
        [3, 4, 5, 6, 7, 8]
    )
]

# Thu - Đông
thu_dong = du_lieu[
    du_lieu["month_of_sale"].isin(
        [9, 10, 11, 12, 1, 2]
    )
]

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌸 Xuân -🍃 Hè")

    st.metric(
        "Doanh thu:",
        f"${xuan_he['revenue'].sum():,.2f}"
    )
    st.write("Doanh số theo danh mục:")
    st.dataframe(
        xuan_he.groupby("category")["sales_count"]
        .sum()
        .sort_values(ascending=False),
        use_container_width=True
    )
with col2:
    st.subheader("🍂 Thu - ❄️ Đông")

    st.metric(
        "Doanh thu:",
        f"${thu_dong['revenue'].sum():,.2f}"
    )
    st.write("Doanh số theo danh mục:")
    st.dataframe(
        thu_dong.groupby("category")["sales_count"]
        .sum()
        .sort_values(ascending=False),
        use_container_width=True
    )

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.subheader("5. So sánh doanh thu")

doanh_thu_theo_mua = pd.DataFrame({
    "Mùa": ["Xuân/Hè", "Thu/Đông"],
    "Doanh thu": [
        xuan_he["revenue"].sum(),
        thu_dong["revenue"].sum()
    ]
})

fig, ax = plt.subplots(figsize=(8, 5))

sns.barplot(
    data=doanh_thu_theo_mua,
    x="Mùa",
    y="Doanh thu",
    hue="Mùa",
    palette=["#E9A9C5", "#879BCB"],
    legend=False,
    ax=ax
)

ax.set_title("So sánh doanh thu theo mùa")
ax.set_xlabel("Mùa trong năm")
ax.set_ylabel("Doanh thu ước tính ($)")

st.pyplot(fig)
plt.close(fig)

st.markdown("""### **Nhận xét**

**1. Mùa Đông - Mùa Xuân:** Cùng nổi bật với trang phục giữ ấm, sản phẩm lễ hội và nhóm khách hàng 18–45 tuổi. Tuy nhiên, mùa Đông thiên về màu trầm, áo khoác; mùa Xuân ưu tiên màu sáng, váy và áo kiểu. Doanh thu mùa Xuân cao nhất (khoảng 4,69 triệu USD), vượt mùa Đông (khoảng 4,21 triệu USD).

**2. Mùa Hè - Mùa Thu:** Cùng duy trì nhu cầu trang phục công sở, thường ngày và chất liệu thoáng nhẹ. Mùa Hè thiên về phong cách tối giản, màu sáng; mùa Thu chuyển sang phong cách thanh lịch, màu trầm. Doanh thu mùa Thu (khoảng 4,52 triệu USD) cao hơn mùa Hè (khoảng 4,35 triệu USD).

### **Kết luận**

Thị trường có hai chu kỳ tiêu dùng chính: **Đông – Xuân** tập trung vào trang phục giữ ấm và lễ hội; **Hè – Thu** chuyển từ phong cách năng động sang thanh lịch. **Mùa Xuân dẫn đầu doanh thu, tiếp đến là mùa Thu.**""")

st.divider()

# Chèn âm thanh
st.audio("assets/audio/NH-BGM_Wedding_Photoshoot.mp3", format="Audio/mp3", loop=True, autoplay=True)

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