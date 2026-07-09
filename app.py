import streamlit as st

# Cấu hình trang web
st.set_page_config(page_title="App Tính Tiền Phòng Trọ", page_icon="🏠", layout="centered")

st.title("🏠 Hệ Thống Tính Tiền Phòng Trọ Tự Động")
st.write("Ứng dụng hỗ trợ chủ trọ tính toán và xuất hóa đơn nhanh chóng cho bao nhiêu phòng cũng được — chỉ cần chỉnh số lượng phòng ở thanh cấu hình bên trái.")

st.divider()

# --- KHỞI TẠO BỘ NHỚ LƯU DỮ LIỆU TỪNG PHÒNG ---
if "du_lieu_phong" not in st.session_state:
    st.session_state.du_lieu_phong = {}

# --- PHẦN 1: CÀI ĐẶT ĐỊNH MỨC GIÁ (Sidebar - dùng chung cho tất cả các phòng) ---
st.sidebar.header("⚙️ Cấu Hình Bảng Giá (Áp dụng chung)")
SO_PHONG = st.sidebar.number_input("Số lượng phòng trọ:", min_value=1, max_value=200, value=10, step=1)
gia_phong = st.sidebar.number_input("Tiền phòng cố định (VNĐ):", min_value=0, value=2500000, step=100000)
gia_dien = st.sidebar.number_input("Giá điện (VNĐ/kWh):", min_value=0, value=3500, step=100)
gia_nuoc = st.sidebar.number_input("Giá nước (VNĐ/khối):", min_value=0, value=15000, step=500)
gia_wifi = st.sidebar.number_input("Tiền Wifi/Phòng (VNĐ):", min_value=0, value=100000, step=10000)
gia_rac = st.sidebar.number_input("Tiền rác & dịch vụ (VNĐ):", min_value=0, value=50000, step=5000)

# Đảm bảo có đủ dữ liệu cho đúng số phòng hiện tại (thêm phòng mới nếu tăng số lượng)
for i in range(1, SO_PHONG + 1):
    if i not in st.session_state.du_lieu_phong:
        st.session_state.du_lieu_phong[i] = {
            "dien_cu": 0, "dien_moi": 0,
            "nuoc_cu": 0, "nuoc_moi": 0,
        }

# --- PHẦN 2: CHỌN PHÒNG CẦN NHẬP SỐ LIỆU ---
st.header("📝 Nhập Số Liệu Tiêu Thụ Theo Phòng")
phong_dang_chon = st.selectbox("Chọn phòng cần nhập/xem số liệu:", list(range(1, SO_PHONG + 1)), format_func=lambda x: f"Phòng {x}")

du_lieu = st.session_state.du_lieu_phong[phong_dang_chon]

col1, col2 = st.columns(2)
with col1:
    st.subheader("⚡ Chỉ số Điện")
    du_lieu["dien_cu"] = st.number_input("Số điện CŨ (kWh):", min_value=0, value=du_lieu["dien_cu"], key=f"dien_cu_{phong_dang_chon}")
    du_lieu["dien_moi"] = st.number_input("Số điện MỚI (kWh):", min_value=0, value=du_lieu["dien_moi"], key=f"dien_moi_{phong_dang_chon}")

with col2:
    st.subheader("💧 Chỉ số Nước")
    du_lieu["nuoc_cu"] = st.number_input("Số nước CŨ (khối):", min_value=0, value=du_lieu["nuoc_cu"], key=f"nuoc_cu_{phong_dang_chon}")
    du_lieu["nuoc_moi"] = st.number_input("Số nước MỚI (khối):", min_value=0, value=du_lieu["nuoc_moi"], key=f"nuoc_moi_{phong_dang_chon}")

# --- PHẦN 3: HÀM TÍNH TOÁN CHO 1 PHÒNG ---
def tinh_tien_phong(d):
    so_dien = d["dien_moi"] - d["dien_cu"]
    so_nuoc = d["nuoc_moi"] - d["nuoc_cu"]
    loi = so_dien < 0 or so_nuoc < 0
    tien_dien = so_dien * gia_dien if not loi else 0
    tien_nuoc = so_nuoc * gia_nuoc if not loi else 0
    tong = gia_phong + tien_dien + tien_nuoc + gia_wifi + gia_rac if not loi else 0
    return {
        "so_dien": so_dien, "so_nuoc": so_nuoc, "loi": loi,
        "tien_dien": tien_dien, "tien_nuoc": tien_nuoc, "tong": tong,
    }

ket_qua = tinh_tien_phong(du_lieu)

st.divider()

# --- PHẦN 4: HIỂN THỊ HÓA ĐƠN CHI TIẾT CHO PHÒNG ĐANG CHỌN ---
st.header(f"📊 Hóa Đơn Chi Tiết - Phòng {phong_dang_chon}")

if ket_qua["loi"]:
    st.error("❌ Lỗi: Số mới không được nhỏ hơn số cũ! Vui lòng kiểm tra lại.")
else:
    st.metric(label="💰 TỔNG SỐ TIỀN CẦN THANH TOÁN", value=f"{ket_qua['tong']:,.0f} VNĐ")

    st.markdown(f"""
| Khoản mục | Chi tiết chỉ số | Thành tiền (VNĐ) |
| :--- | :--- | :--- |
| **🏠 Tiền phòng cố định** | | {gia_phong:,.0f} |
| **⚡ Tiền điện** | {ket_qua['so_dien']} kWh x {gia_dien:,.0f}đ | {ket_qua['tien_dien']:,.0f} |
| **💧 Tiền nước** | {ket_qua['so_nuoc']} khối x {gia_nuoc:,.0f}đ | {ket_qua['tien_nuoc']:,.0f} |
| **🌐 Tiền Wifi** | Gói cố định | {gia_wifi:,.0f} |
| **🗑️ Tiền rác & dịch vụ** | Gói cố định | {gia_rac:,.0f} |
""")

    st.subheader("📱 Tin nhắn gửi nhanh")
    tin_nhan = (
        f"Thông báo tiền phòng {phong_dang_chon} tháng này:\n"
        f"- Tiền phòng: {gia_phong:,.0f}đ\n"
        f"- Điện: {ket_qua['so_dien']}kWh ({ket_qua['tien_dien']:,.0f}đ)\n"
        f"- Nước: {ket_qua['so_nuoc']} khối ({ket_qua['tien_nuoc']:,.0f}đ)\n"
        f"- Wifi + Rác: {(gia_wifi + gia_rac):,.0f}đ\n"
        f"=> TỔNG: {ket_qua['tong']:,.0f}đ. Các bạn chuyển khoản sớm nhé!"
    )
    st.text_area("Copy đoạn văn bản này để gửi cho phòng trọ:", value=tin_nhan, height=150, key=f"tin_nhan_{phong_dang_chon}")

# --- PHẦN 5: BẢNG TỔNG HỢP TOÀN BỘ CÁC PHÒNG ---
st.divider()
st.header("🏘️ Bảng Tổng Hợp Toàn Dãy Trọ")

hang = []
tong_toan_day = 0
co_loi_phong_nao = False

for i in range(1, SO_PHONG + 1):
    d = st.session_state.du_lieu_phong[i]
    kq = tinh_tien_phong(d)
    if kq["loi"]:
        co_loi_phong_nao = True
        hang.append(f"| Phòng {i} | {d['dien_cu']} | {d['dien_moi']} | ⚠️ Lỗi | {d['nuoc_cu']} | {d['nuoc_moi']} | ⚠️ Lỗi | - |")
    else:
        tong_toan_day += kq["tong"]
        hang.append(
            f"| Phòng {i} | {d['dien_cu']} | {d['dien_moi']} | {kq['so_dien']} kWh | {d['nuoc_cu']} | {d['nuoc_moi']} | {kq['so_nuoc']} khối | {kq['tong']:,.0f} |"
        )

bang_md = (
    "| Phòng | Điện cũ | Điện mới | Điện tiêu thụ | Nước cũ | Nước mới | Nước tiêu thụ | Tổng tiền (VNĐ) |\n"
    "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n" + "\n".join(hang)
)
st.markdown(bang_md)

if co_loi_phong_nao:
    st.warning("⚠️ Một số phòng có số liệu chưa hợp lệ, chưa được cộng vào tổng doanh thu bên dưới.")

st.metric(label="💰 TỔNG DOANH THU TOÀN DÃY TRỌ THÁNG NÀY", value=f"{tong_toan_day:,.0f} VNĐ")
