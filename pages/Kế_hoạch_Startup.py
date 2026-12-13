import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import streamlit.components.v1 as components

st.set_page_config(page_title="Kế hoạch Startup - UNCUTJEM", layout="wide", page_icon="🌺")
st.logo("assets/image/background-removed.png")

if st.button("← Quay lại"):
    st.switch_page("Trang_chủ.py")

left, right = st.columns([1, 15], vertical_alignment="center")
with left:
    st.image("assets/image/background-removed.png", width=200)
with right:
    st.title("♡ UNCUTJEM ♡")

st.header("Kế hoạch Startup")

st.write("### Mục tiêu:")
st.write("""
- Giới thiệu UNCUTJEM.
- Business Model Canvas.
- Phân tích thị trường.
- Chiến lược kinh doanh.
- Kế hoạch tài chính và gọi vốn.
""")

st.subheader("1. Giới thiệu thương hiệu")

col1, col2 = st.columns([10, 15])

with col1:
    st.image("assets/image/U.png", width=700)

with col2:
    st.write("### UNCUTJEM")
    st.write("Lên ý tưởng từ cuối năm 2025 và thực hiện vào năm 2026, UNCUTJEM được tạo nên như một tuyên ngôn thời trang dành riêng cho những cô gái từ 18 đến 35 tuổi - thế hệ phụ nữ hiện đại, tự tin và không bao giờ ngại thể hiện sự khác biệt của bản thân. Chúng tôi tin rằng thời trang không chỉ là vẻ bề ngoài, mà còn là cách bạn khẳng định cái tôi độc bản và trách nhiệm với tương lai. Chính vì vậy, UNCUTJEM kiên định theo đuổi hành trình thời trang bền vững, đặt sự tỉ mỉ vào từng chất liệu thân thiện với môi trường nhưng vẫn giữ vững mức giá hợp lý để mọi cô gái đều có thể dễ dàng tiếp cận và tự do làm mới tủ đồ của mình. Lấy cảm hứng từ những viên ngọc thô chưa qua mài giũa - mang vẻ đẹp nguyên bản, gai góc nhưng đầy lôi cuốn - mỗi thiết kế của UNCUTJEM là sự dung hòa hoàn hảo giữa hai thái cực: một chút nổi loạn đầy bản năng, phóng khoáng kết hợp cùng nét quyến rũ, tinh tế và thời thượng (chic). Không chạy theo những khuôn mẫu rập khuôn, trang phục của chúng tôi giúp bạn tự tin tỏa sáng theo cách riêng, dù là trong những khoảnh khắc đời thường năng động hay những buổi tiệc đêm đầy cuốn hút.")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.header("2. Các sản phẩm")
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.image("assets/image/tải xuống (1).jfif", width=400)
        st.write("#### Áo")
        st.write("Các sản phẩm áo thời trang")

with col2:
    with st.container(border=True):
        st.image("assets/image/Sandy Liang.jfif", width=400)
        st.write("#### Chân váy")
        st.write("Các sản phẩm chân váy.")

with col3:
    with st.container(border=True):
        st.image("assets/image/quần.jfif", width=400)
        st.write("#### Quần")
        st.write("Các sản phẩm quần thời trang.")

col4, col5, col6 = st.columns(3)

with col4:
    with st.container(border=True):
        st.image("assets/image/Silver leather wedges, Prada, Italy, 2005 ￼.jfif", width=400)
        st.write("#### Giày")
        st.write("Các sản phẩm giày thời trang.")

with col5:
    with st.container(border=True):
        st.image("assets/image/trang sức", width=400)
        st.write("#### Trang sức")
        st.write("Các sản phẩm trang sức thời trang.")

with col6:
    with st.container(border=True):
        st.image("assets/image/túi.jfif", width=400)
        st.write("#### Túi")
        st.write("Các sản phẩm túi thời trang.")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.subheader("3. Tầm nhìn, sứ mệnh và giá trị cốt lõi")
col1, col2, col3 = st.columns(3)

with col1:
    st.write("#### Tầm nhìn")
    st.write("""
    - Điểm chạm phong cách 18-35: Trở thành thương hiệu thời trang được yêu thích cho phụ nữ 18-35 tuổi yêu thích sự khác biệt và tự do thể hiện cá tính. 
    - Bền vững và thời thượng song hành: Khẳng định vị thế thương hiệu kết hợp hài hòa giữa thời trang bền vững, mức giá dễ tiếp cận và tinh thần thời thượng (chic).""")
        
with col2:
    st.write("#### Sứ mệnh")
    st.write("""
    - Thời trang bền vững giá hợp lý: Mang đến các thiết kế bền vững với mức giá hợp lý để nhiều khách hàng dễ dàng lựa chọn.
    - Bản năng và nét quyến rũ: Tạo ra những trang phục cân bằng giữa sự nổi loạn đầy bản năng và vẻ đẹp cuốn hút, tinh tế.""")

with col3:
    st.write("#### Giá trị cốt lõi")
    st.write("""
    - Khác biệt bản lĩnh: Khuyến khích phụ nữ tự tin là chính mình và không ngại phá vỡ khuôn mẫu.
    - Bền vững có trách nhiệm: Ưu tiên lựa chọn và sản xuất hướng tới sự bền vững lâu dài.
    - Cân bằng cuốn hút: Giữ sự hài hòa giữa nét nổi loạn nguyên bản và vẻ thanh lịch, thời thượng.
    - Dễ tiếp cận: Đảm bảo mức giá hợp lý đi kèm chất lượng và thẩm mỹ rõ ràng.""")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Đọc file
st.subheader("4. Đọc file")
@st.cache_data
def load_data():
    du_lieu_kinh_doanh = pd.read_csv("data/main_data/ke_hoach_startup.csv")
    return du_lieu_kinh_doanh

du_lieu_kinh_doanh = load_data()

st.write("#### Dữ liệu kinh doanh UNCUTJEM")
st.dataframe(du_lieu_kinh_doanh, use_container_width=True)

# Tính toán các chỉ số tài chính
total_revenue = du_lieu_kinh_doanh["Revenue_VND"].sum()
total_cost = du_lieu_kinh_doanh["Recorded_Total_Cost_VND"].sum()
total_profit = du_lieu_kinh_doanh["Estimated_Profit_VND"].sum()
profit_margin = (total_profit / total_revenue) * 100

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

# Hiển thị các chỉ số lên Streamlit
st.subheader("5. Tổng quan tài chính")
st.write("#### 5.1. Tính toán các chỉ số tài chính")

col1, col2, col3, col4 = st.columns([2, 2, 2, 1])

with col1:
    st.metric(
        "Tổng doanh thu:",
        f"{total_revenue:,.0f} ₫"
    )

with col2:
    st.metric(
        "Tổng chi phí:",
        f"{total_cost:,.0f} ₫"
    )

with col3:
    st.metric(
        "Lợi nhuận ước tính:",
        f"{total_revenue:,.0f} ₫"
    )

with col4:
    st.metric(
        "Tỷ suất lợi nhuận:",
        f"{profit_margin:,.0f} %"
    )

st.write("""### Nhận xét:
- **Tập trung vào chi phí cố định:** Tiền thuê mặt bằng chiếm tỷ trọng áp đảo (50,5%), tạo áp lực lớn lên chi phí vận hành cố định.
- **Chi phí vận hành & tiếp thị cao:** Chi phí khác (28,7%) và Marketing (19,0%) chiếm gần một nửa tổng chi phí, cần được rà soát để tối ưu dòng tiền.
- **Chi phí trực tiếp cực thấp:** Chi phí sản phẩm (1,2%) và Quảng cáo (0,6%) rất nhỏ, giúp giữ biên lợi nhuận cao nhưng cần cân nhắc thêm về ngân sách đầu tư chất liệu bền vững theo đúng định vị thương hiệu.
""")

# Biểu đồ doanh thu theo thời gian
st.subheader("6. Biểu đồ")
st.write("#### 6.1. Biểu đồ doanh thu theo thời gian")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    du_lieu_kinh_doanh["Date"],
    du_lieu_kinh_doanh["Revenue_VND"],
    marker="o",
    label="Doanh thu"
)

ax.set_title("Doanh thu theo tháng (01/2025 - 11/2026)")
ax.set_xlabel("Thời gian")
ax.set_ylabel("Doanh thu (VND)")
ax.tick_params(axis="x", rotation=45)
ax.legend()
ax.grid(True)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.write(""" ### Nhận xét: 
Doanh thu theo tháng có sự biến động rất mạnh và thiếu ổn định, nhưng ghi nhận mức tăng trưởng bứt phá vào đầu năm 2026.
- **Giai đoạn thấp điểm:** Doanh thu chạm đáy dưới 0,2 tỷ VNĐ vào các tháng 06/2025, 08/2025 và 07/2026.
- **Giai đoạn bứt phá:** Đạt đỉnh cao nhất gần 1 tỷ VNĐ vào tháng 02/2026, ngoài ra cũng duy trì mức cao trên 0,7 tỷ VNĐ vào cuối năm 2025 (tháng 10, 11) và các tháng 04, 06/2026.
- **Xu hướng gần nhất:** Sau nhịp phục hồi nhẹ vào tháng 08/2026 (gần 0,7 tỷ VNĐ), doanh thu đang có dấu hiệu sụt giảm liên tiếp từ tháng 09 đến tháng 11/2026 (về mức hơn 0,25 tỷ VNĐ).""")

st.write("#### 6.2. Biểu đồ so sánh doanh thu, chi phí và lợi nhuận")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(du_lieu_kinh_doanh["Date"], du_lieu_kinh_doanh["Revenue_VND"], marker="o", label="Doanh thu")
ax.plot(du_lieu_kinh_doanh["Date"], du_lieu_kinh_doanh["Recorded_Total_Cost_VND"], marker="o", label="Tổng chi phí")
ax.plot(du_lieu_kinh_doanh["Date"], du_lieu_kinh_doanh["Estimated_Profit_VND"], marker="o", label="Lợi nhuận")

ax.set_title("Tình hình tài chính theo tháng (01/2025 - 11/2026)")
ax.set_xlabel("Thời gian")
ax.set_ylabel("Giá trị (VND)")
ax.tick_params(axis="x", rotation=45)
ax.legend()
ax.grid(True)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

("""### Nhận xét:
Biểu đồ cho thấy tình hình tài chính biến động mạnh theo chu kỳ mùa vụ nhưng duy trì được biên lợi nhuận rất tốt nhờ chi phí được kiểm soát ổn định ở mức thấp.
- **Biên lợi nhuận cao:** Đường lợi nhuận (xanh lá) luôn bám sát đường doanh thu (xanh dương) do tổng chi phí (cam) duy trì ổn định quanh mức 0,04 - 0,07 tỷ VNĐ trong phần lớn thời gian.
- **Đỉnh và đáy rõ rệt:** Lợi nhuận đạt đỉnh gần 0,93 tỷ VNĐ vào tháng 02/2026 và chạm đáy (gần như hòa vốn, khoảng 0,05 tỷ VNĐ) vào tháng 06/2025 và 07/2026.
- **Cảnh báo gần nhất:** Giai đoạn từ tháng 09 đến 11/2026 ghi nhận đà giảm sâu của cả doanh thu lẫn lợi nhuận, đặc biệt tháng 10/2026 chi phí bất ngờ tăng vọt lên gần 0,18 tỷ VNĐ làm thu hẹp đáng kể biên lợi nhuận.""")

st.write("#### 6.3. Biểu đồ cơ cấu chi phí")

cost_data = {
    "Tiền thuê mặt bằng": du_lieu_kinh_doanh["Rent_Cost_VND"].sum(),
    "Chi phí quảng cáo": du_lieu_kinh_doanh["Advertising_Budget_VND"].sum(),
    "Chi phí sản phẩm": du_lieu_kinh_doanh["Product_Cost_VND"].sum(),
    "Chi phí Marketing": du_lieu_kinh_doanh["Marketing_Cost_VND"].sum(),
    "Chi phí khác": du_lieu_kinh_doanh["Other_Business_Costs_VND"].sum()
}

cost_df = pd.Series(cost_data)

fig, ax = plt.subplots(figsize=(8, 6))

ax.pie(
    cost_df,
    labels=cost_df.index,
    autopct="%1.1f%%",
    startangle=180
)

ax.set_title("Cơ cấu chi phí kinh doanh của UNCUTJEM")

st.pyplot(fig)
plt.close(fig)

("""### Nhận xét:
Cơ cấu chi phí của UNCUTJEM có sự chênh lệch rất lớn, tập trung chủ yếu vào chi phí cố định và vận hành cơ bản thay vì chi phí sản xuất trực tiếp.
- **Chi phí chiếm tỷ trọng lớn nhất:** Tiền thuê mặt bằng chiếm tới hơn một nửa tổng chi phí (50,5%), tạo áp lực chi phí cố định cao lên hoạt động kinh doanh.
- **Nhóm chi phí vận hành & tiếp thị:** Chi phí khác đứng thứ hai (28,7%) và Marketing chiếm 19,0% – đây là hai khoản mục cần được rà soát kỹ để tối ưu hóa hiệu quả dòng tiền.
- **Chi phí sản xuất & quảng cáo rất thấp:** Chi phí sản phẩm (1,2%) và Quảng cáo (0,6%) chiếm tỷ trọng cực kỳ nhỏ, giúp biên lợi nhuận gộp duy trì ở mức cao nhưng cũng đặt ra câu hỏi về ngân sách đầu tư chất liệu bền vững theo định hướng thương hiệu.""")

# Đánh giá hiệu quả kinh doanh
average_revenue = du_lieu_kinh_doanh["Revenue_VND"].mean()
average_cost = du_lieu_kinh_doanh["Recorded_Total_Cost_VND"].mean()
average_profit = du_lieu_kinh_doanh["Estimated_Profit_VND"].mean()
best_month = du_lieu_kinh_doanh.loc[
    du_lieu_kinh_doanh["Estimated_Profit_VND"].idxmax()
]

worst_month = du_lieu_kinh_doanh.loc[
    du_lieu_kinh_doanh["Estimated_Profit_VND"].idxmin()
]
# Khu vực tính

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")

st.subheader("7. Phân tích và đánh giá tình hình tài chính")
st.write("#### 7.1. Đánh giá hiệu quả kinh doanh")

st.write(f"Doanh thu trung bình: {average_revenue:,.0f} ₫")
st.write(f"Chi phí trung bình: {average_cost:,.0f} ₫")
st.write(f"Lợi nhuận trung bình: {average_profit:,.0f} ₫")

st.write(
    f"Tháng có lợi nhuận cao nhất: {best_month['Date']}"
)
st.write(
    f"Tháng có lợi nhuận thấp nhất: {worst_month['Date']}"
)

# Đánh giá xu hướng kinh doanh
first_revenue = du_lieu_kinh_doanh.iloc[0]["Revenue_VND"]
last_revenue = du_lieu_kinh_doanh.iloc[-1]["Revenue_VND"]

tang_truong = (
    (last_revenue + first_revenue)
    / first_revenue
) * 100

st.write("#### 7.2. Xu hướng doanh thu")
st.write(f"Tăng trưởng doanh thu: {tang_truong:.2f}%")

st.image("assets/image/tumblr_6cdfce5923471187cb78b1b075d80e93_b03f21ff_2048.png")
# Đánh giá tiềm năng đầu tư
st.subheader("8. Kêu gọi đầu tư")
st.write("#### 8.1 Đánh giá tiềm năng đầu tư")

if profit_margin > 0:
    st.success(
        "Dữ liệu ghi nhận lợi nhuận ước tính dương. UNCUTJEM có cơ sở để tiếp tục đánh giá khả năng mở rộng hoạt động kinh doanh."
    )
else:
    st.warning(
        "Dữ liệu ghi nhận kết quả kinh doanh chưa có lãi. Cần xem xét lại chi phí và chiến lược kinh doanh."
    )

st.write("#### 8.2 Định hướng sử dung vốn đầu tư")
st.write("""
UNCUTJEM hướng đến việc sử dụng nguồn vốn đầu tư để:

- Phát triển sản phẩm và bộ sưu tập mới.
- Tăng cường hoạt động marketing.
- Mở rộng kênh phân phối.
- Nâng cao năng lực vận hành và phát triển thương hiệu.
""")

st.divider()

# Chèn âm thanh
st.audio("assets/audio/Style Savvy Apartment Theme.mp3", format="Audio/mp3", loop=True, autoplay=True)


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