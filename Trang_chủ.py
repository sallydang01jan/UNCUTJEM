import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Trang chủ - UNCUTJEM", layout="wide", page_icon="🌺")
st.logo("assets/image/background-removed.png")

left, right = st.columns([1, 15], vertical_alignment="center")
with left:
    st.image("assets/image/background-removed.png", width=200)
with right:
    st.title("♡ UNCUTJEM ♡")

st.header("Trang chủ")

st.subheader("Giới thiệu bản thân")
col1, col2 = st.columns([0.45, 1.5])
with col1:
    with st.container(border=True):
        st.image("assets/image/z7153165779696_9357ad3fe437a8428f2646e43bb4a249.jpg", width=250)
with col2:
    with st.container(border=True):
        st.markdown("""
        ### Họ và tên: Đặng Kim Ngân
        ### Năm sinh: 31/12/2008
        ### Tuổi: 17
        ### Tên tiếng Anh: Sally
        ### Học lớp: PT - CSA03
        ### Sở thích: Sáng tạo, nghe nhạc, hội họa, nấu ăn, 
        ### viết truyện, và học tập
        """)

# Giới thiệu
st.subheader("Tổng quan bài dự án")
col1, col2 = st.columns(2)
with col1:
    st.write("""Chào mừng bạn đến với UNCUTJEM - dự án cuối khóa tâm huyết của mình, nơi tổng hợp và chia sẻ những góc nhìn thực tế từ quá trình phân tích dữ liệu bài bản.
Tại đây, bạn có thể khám phá ba nội dung chính:
- Báo cáo phân tích theo mùa: Cập nhật biến động thị trường, nhận diện xu hướng và cơ hội qua từng giai đoạn.
- Mô hình dự đoán đầu tư: Các công cụ định lượng từ dữ liệu thực tế giúp đánh giá rủi ro và tìm điểm sáng tiềm năng.
- Lộ trình kế hoạch startup: Chiến lược hoàn chỉnh từ mô hình kinh doanh, tài chính đến các bước triển khai thực tế.

Hy vọng những chia sẻ này sẽ mang lại cho bạn nhiều góc nhìn giá trị. Cùng khám phá chi tiết từng phần ngay bên dưới nhé!""")
with col2:
    st.image("assets/image/uncutjem (3).png", width=800)

st.subheader("Ngôn ngữ sử dụng")
st.markdown("""
- Python (ngôn ngữ chính)
- Pandas + NumPy (Nhập, xử lí và phân tích file)
- Matplotlib + Seaborn (Trực quan hóa)
- Scikit-learn (Machine Learning)
- Streamlit (Đưa kết quả lên trang web mà không cần code)
""")

# 3 phần chính
st.subheader("3 phần chính")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Kế hoạch Startup", key="btn_startup", use_container_width=True):
        st.switch_page("pages/Kế_hoạch_Startup.py")

with col2:
    if st.button("Mô phỏng dự đoán đầu tư", key="btn_du_doan_dau_tu", use_container_width=True):
        st.switch_page("pages/Mô_phỏng_dự_đoán_đầu_tư.py")

with col3:
    if st.button("Phân tích mùa", key="btn_phan_tich_mua", use_container_width=True):
        st.switch_page("pages/Phân_tích_mùa.py")

st.divider()

# Chèn âm thanh
st.audio("assets/audio/NH-BGM_Audio_011_Bossa_Hifi.mp3", format="Audio/mp3", loop=True, autoplay=True)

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