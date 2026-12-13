import streamlit as st

st.set_page_config(page_title="Liên hệ - UNCUTJEM", layout="wide", page_icon="🌺")
st.logo("assets/image/background-removed.png")

if st.button("← Quay lại"):
    st.switch_page("Trang_chủ.py")

left, right = st.columns([1, 15], vertical_alignment="center")
with left:
    st.image("assets/image/background-removed.png", width=200)
with right:
    st.title("♡ UNCUTJEM ♡")

st.write("""
Nếu thầy cô và các bạn cần liên hệ, hãy kết nối em qua:
""")
col1, col2, col3 = st.columns(3)

with col1:
    st.link_button("Facebook", "https://www.facebook.com/angngan.978626/", use_container_width=True)
with col2:
    st.link_button("GitHub", "https://github.com/sallydang01jan", use_container_width=True)
with col3:
    st.link_button("Instagram", "https://instagram.com/sally_ngan_dang", use_container_width=True)
    
col4, col5 = st.columns(2)
with col4:
    st.link_button("📧 Email", "mailto:sally01january@gmail.com", use_container_width=True)
with col5:
    st.link_button("📞 Điện thoại", "tel:+840858412999", use_container_width=True)

st.divider()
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