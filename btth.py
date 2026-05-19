from datetime import datetime

ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể: "))
chi_phi_kham = float(input("Nhập chi phí khám: "))

nam_hien_tai = datetime.now().year

if ten == "":
    print("Lỗi: Tên không được để trống")

elif nam_sinh < 1900 or nam_sinh > nam_hien_tai:
    print("Lỗi: Năm sinh không hợp lệ")

elif so_ngay_benh < 0:
    print("Lỗi: Số ngày bị bệnh phải >= 0")

elif nhiet_do < 30 or nhiet_do > 45:
    print("Lỗi: Nhiệt độ không hợp lệ")

elif chi_phi_kham <= 0:
    print("Lỗi: Chi phí khám phải > 0")

else:
    tuoi = nam_hien_tai - nam_sinh

    phu_phi = chi_phi_kham * 0.1
    tong_chi_phi = chi_phi_kham + phu_phi

    if nhiet_do > 38 and so_ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            uu_tien = "Cấp cứu"
        else:
            uu_tien = "Ưu tiên cao"
    else:
        uu_tien = "Bình thường"

    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    print("\n===== KẾT QUẢ =====")
    print("Tên bệnh nhân:", ten)
    print("Tuổi:", tuoi)
    print("Tình trạng:", tinh_trang)
    print("Ưu tiên:", uu_tien)
    print("Phụ phí:", phu_phi)
    print("Tổng chi phí:", tong_chi_phi)
    print("Mức chi phí:", muc_chi_phi)