import streamlit as st
import pandas as pd

# =========================
# 1. DỮ LIỆU 10 SINH VIÊN
# =========================
data = {
    "Họ tên": ["lan", "thy", "phúc", "như", "ngoan",
              "du", "vy", "anh", "mai", "linh"],
    "Chuyên cần": [10, 10, 7, 9, 7, 8, 9, 10, 10, 9],
    "Giữa kỳ": [10, 8, 6, 9, 7, 8, 8, 10, 10, 6],
    "Cuối kỳ": [9, 9, 5, 8, 8, 8, 9, 10, 9, 5]
}

df = pd.DataFrame(data)

# Công thức tính điểm tổng kết: 20% chuyên cần, 30% giữa kỳ, 50% cuối kỳ
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2
    + df["Giữa kỳ"] * 0.3
    + df["Cuối kỳ"] * 0.5
).round(1)


# =========================
# 2. HÀM XẾP LOẠI
# =========================
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)


# =========================
# 3. GIAO DIỆN WEB APP
# =========================
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm của 10 sinh viên.")

# Bảng điểm
st.subheader("1. Bảng điểm 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê chung
st.subheader("2. Thống kê kết quả")

diem_trung_binh = round(df["Tổng kết"].mean(), 2)
diem_cao_nhat = df["Tổng kết"].max()
diem_thap_nhat = df["Tổng kết"].min()
so_sinh_vien_dat = len(df[df["Tổng kết"] >= 5])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình lớp", diem_trung_binh)
col2.metric("Điểm cao nhất", diem_cao_nhat)
col3.metric("Điểm thấp nhất", diem_thap_nhat)
col4.metric("Số sinh viên đạt", so_sinh_vien_dat)

# Sinh viên cao nhất và thấp nhất
st.subheader("3. Sinh viên có điểm cao nhất và thấp nhất")

col1, col2 = st.columns(2)

with col1:
    st.write("**Sinh viên có điểm cao nhất**")
    st.dataframe(
        df[df["Tổng kết"] == diem_cao_nhat][["Họ tên", "Tổng kết", "Xếp loại"]],
        hide_index=True,
        use_container_width=True
    )

with col2:
    st.write("**Sinh viên có điểm thấp nhất**")
    st.dataframe(
        df[df["Tổng kết"] == diem_thap_nhat][["Họ tên", "Tổng kết", "Xếp loại"]],
        hide_index=True,
        use_container_width=True
    )

# Chọn sinh viên
st.subheader("4. Tra cứu điểm sinh viên")

ten_sinh_vien = st.selectbox("Chọn một sinh viên:", df["Họ tên"])
sinh_vien = df[df["Họ tên"] == ten_sinh_vien].iloc[0]

st.write("**Thông tin điểm của sinh viên:**")
c1, c2, c3 = st.columns(3)
c1.metric("Chuyên cần", sinh_vien["Chuyên cần"])
c2.metric("Giữa kỳ", sinh_vien["Giữa kỳ"])
c3.metric("Cuối kỳ", sinh_vien["Cuối kỳ"])

c4, c5 = st.columns(2)
c4.metric("Điểm tổng kết", sinh_vien["Tổng kết"])
c5.metric("Xếp loại", sinh_vien["Xếp loại"])

# Biểu đồ
st.subheader("5. Biểu đồ điểm tổng kết của 10 sinh viên")
bieu_do = df.set_index("Họ tên")[["Tổng kết"]]
st.bar_chart(bieu_do)

# Thông tin người tạo
st.markdown("---")
st.caption("Người thực hiện: Võ Thị Minh Thanh")
st.caption("MSSV: Vui lòng điền mã số sinh viên của bạn.")
