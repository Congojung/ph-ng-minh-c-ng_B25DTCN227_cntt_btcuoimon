import json
import os
from tabulate import tabulate

DATA_FILE = "data.json"

# ------------------ HÀM TIỆN ÍCH ------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def tinh_diem(ban_thang, kien_tao):
    return (ban_thang * 2) + kien_tao

def xep_danh_hieu(diem):
    if diem > 40:
        return "Vàng"
    elif diem > 20:
        return "Bạc"
    else:
        return "Đồng"

# ------------------ CHỨC NĂNG ------------------
def hien_thi(ds):
    if not ds:
        print("⚠️ Danh sách trống.")
        return
    table = [[ct["ma_ct"], ct["ten_ct"], ct["so_tran"], ct["ban_thang"], ct["kien_tao"], ct["diem_thanh_tich"], ct["danh_hieu"]] for ct in ds]
    print(tabulate(table, headers=["Mã CT", "Tên", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"], tablefmt="grid"))

def them_moi(ds):
    ma_ct = input("Nhập mã cầu thủ: ").strip()
    if any(ct["ma_ct"] == ma_ct for ct in ds):
        print("⚠️ Mã cầu thủ đã tồn tại!")
        return
    ten_ct = input("Nhập tên cầu thủ: ").strip()
    so_tran = int(input("Số trận: "))
    ban_thang = int(input("Bàn thắng: "))
    kien_tao = int(input("Kiến tạo: "))
    diem = tinh_diem(ban_thang, kien_tao)
    danh_hieu = xep_danh_hieu(diem)
    ds.append({
        "ma_ct": ma_ct,
        "ten_ct": ten_ct,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    })
    save_data(ds)
    print("✅ Đã thêm cầu thủ thành công!")

def cap_nhat(ds):
    ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").strip()
    for ct in ds:
        if ct["ma_ct"] == ma_ct:
            ct["ban_thang"] = int(input("Nhập bàn thắng mới: "))
            ct["kien_tao"] = int(input("Nhập kiến tạo mới: "))
            ct["diem_thanh_tich"] = tinh_diem(ct["ban_thang"], ct["kien_tao"])
            ct["danh_hieu"] = xep_danh_hieu(ct["diem_thanh_tich"])
            save_data(ds)
            print("✅ Đã cập nhật thành công!")
            return
    print("⚠️ Không tìm thấy cầu thủ!")

def xoa(ds):
    ma_ct = input("Nhập mã cầu thủ cần xóa: ").strip()
    for ct in ds:
        if ct["ma_ct"] == ma_ct:
            confirm = input(f"Bạn có chắc muốn xóa {ct['ten_ct']}? (y/n): ").lower()
            if confirm == "y":
                ds.remove(ct)
                save_data(ds)
                print("✅ Đã xóa cầu thủ.")
            return
    print("⚠️ Không tìm thấy cầu thủ!")

def tim_kiem(ds):
    key = input("Nhập tên hoặc mã cầu thủ cần tìm: ").strip().lower()
    ket_qua = [ct for ct in ds if key in ct["ten_ct"].lower() or key == ct["ma_ct"].lower()]
    hien_thi(ket_qua)

def sap_xep(ds):
    print("1. Sắp xếp theo điểm giảm dần")
    print("2. Sắp xếp theo bàn thắng giảm dần")
    chon = input("Chọn kiểu sắp xếp: ")
    if chon == "1":
        ds.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
    elif chon == "2":
        ds.sort(key=lambda x: x["ban_thang"], reverse=True)
    else:
        print("⚠️ Lựa chọn không hợp lệ.")
        return
    hien_thi(ds)

def thong_ke_danh_hieu(ds):
    vang = sum(1 for ct in ds if ct["danh_hieu"] == "Vàng")
    bac = sum(1 for ct in ds if ct["danh_hieu"] == "Bạc")
    dong = sum(1 for ct in ds if ct["danh_hieu"] == "Đồng")
    print(f"🏅 Vàng: {vang}, 🥈 Bạc: {bac}, 🥉 Đồng: {dong}")

def cau_thu_nhieu_it_danh_hieu(ds):
    if not ds:
        print("⚠️ Danh sách trống.")
        return
    max_diem = max(ds, key=lambda x: x["diem_thanh_tich"])["diem_thanh_tich"]
    min_diem = min(ds, key=lambda x: x["diem_thanh_tich"])["diem_thanh_tich"]
    print("🏆 Cầu thủ có nhiều danh hiệu nhất:")
    hien_thi([ct for ct in ds if ct["diem_thanh_tich"] == max_diem])
    print("🥉 Cầu thủ có ít danh hiệu nhất:")
    hien_thi([ct for ct in ds if ct["diem_thanh_tich"] == min_diem])

# ------------------ MENU CHÍNH ------------------
def menu():
    ds = load_data()
    while True:
        print("\n===== QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm mới cầu thủ")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Sắp xếp danh sách cầu thủ")
        print("7. Thống kê danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Hiển thị cầu thủ có nhiều và ít danh hiệu nhất")
        print("10. Thoát")
        chon = input("👉 Chọn chức năng (1-10): ")
        if chon == "1":
            hien_thi(ds)
        elif chon == "2":
            them_moi(ds)
        elif chon == "3":
            cap_nhat(ds)
        elif chon == "4":
            xoa(ds)
        elif chon == "5":
            tim_kiem(ds)
        elif chon == "6":
            sap_xep(ds)
        elif chon == "7":
            thong_ke_danh_hieu(ds)
        elif chon == "8":
            thong_ke_danh_hieu(ds)
        elif chon == "9":
            cau_thu_nhieu_it_danh_hieu(ds)
        elif chon == "10":
            print("👋 Thoát chương trình. Tạm biệt!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    menu()
