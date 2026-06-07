import json

DATA_FILE = "data.json"


def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_data(players):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(players, f, ensure_ascii=False, indent=4)


def tinh_diem_va_danh_hieu(ban_thang, kien_tao):
    diem = ban_thang * 2 + kien_tao

    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"

    return diem, danh_hieu


def hien_thi(players):
    if not players:
        print("Danh sách trống!")
        return

    print("-" * 100)
    print(
        f"{'Mã':<10}{'Tên':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm':<10}{'Danh hiệu':<10}"
    )
    print("-" * 100)

    for p in players:
        print(
            f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem']:<10}{p['danh_hieu']:<10}"
        )


def them_moi(players):
    ma = input("Nhập mã cầu thủ: ")

    for p in players:
        if p["ma_ct"] == ma:
            print("Mã cầu thủ đã tồn tại!")
            return

    ten = input("Nhập tên cầu thủ: ")

    so_tran = int(input("Nhập số trận: "))
    ban_thang = int(input("Nhập bàn thắng: "))
    kien_tao = int(input("Nhập kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Dữ liệu không hợp lệ!")
        return

    diem, danh_hieu = tinh_diem_va_danh_hieu(ban_thang, kien_tao)

    player = {
        "ma_ct": ma,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem": diem,
        "danh_hieu": danh_hieu
    }

    players.append(player)
    save_data(players)
    print("Thêm thành công!")


def cap_nhat(players):
    ma = input("Nhập mã cầu thủ cần cập nhật: ")

    for p in players:
        if p["ma_ct"] == ma:
            p["ban_thang"] = int(input("Bàn thắng mới: "))
            p["kien_tao"] = int(input("Kiến tạo mới: "))

            p["diem"], p["danh_hieu"] = tinh_diem_va_danh_hieu(
                p["ban_thang"],
                p["kien_tao"]
            )

            save_data(players)
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ!")


def xoa(players):
    ma = input("Nhập mã cầu thủ cần xóa: ")

    for p in players:
        if p["ma_ct"] == ma:
            chon = input("Bạn có chắc muốn xóa? (y/n): ")

            if chon.lower() == "y":
                players.remove(p)
                save_data(players)
                print("Đã xóa!")
            return

    print("Không tìm thấy cầu thủ!")


def tim_kiem(players):
    key = input("Nhập mã hoặc tên cầu thủ: ").lower()

    ket_qua = []

    for p in players:
        if key in p["ma_ct"].lower() or key in p["ten"].lower():
            ket_qua.append(p)

    hien_thi(ket_qua)


def sap_xep(players):
    print("1. Theo điểm thành tích giảm dần")
    print("2. Theo bàn thắng giảm dần")

    chon = input("Chọn: ")

    if chon == "1":
        players.sort(key=lambda x: x["diem"], reverse=True)
    elif chon == "2":
        players.sort(key=lambda x: x["ban_thang"], reverse=True)

    hien_thi(players)


def thong_ke_danh_hieu(players):
    vang = 0
    bac = 0
    dong = 0

    for p in players:
        if p["danh_hieu"] == "Vàng":
            vang += 1
        elif p["danh_hieu"] == "Bạc":
            bac += 1
        else:
            dong += 1

    print("Vàng:", vang)
    print("Bạc :", bac)
    print("Đồng:", dong)


def thong_ke_so_luong(players):
    thong_ke_danh_hieu(players)


def nhieu_it_nhat(players):
    if not players:
        print("Danh sách trống!")
        return

    max_diem = max(players, key=lambda x: x["diem"])["diem"]
    min_diem = min(players, key=lambda x: x["diem"])["diem"]

    print("\nCầu thủ có thành tích cao nhất:")
    hien_thi([p for p in players if p["diem"] == max_diem])

    print("\nCầu thủ có thành tích thấp nhất:")
    hien_thi([p for p in players if p["diem"] == min_diem])


def menu():
    players = load_data()

    while True:
        print("\n===== QUẢN LÝ CẦU THỦ =====")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm mới cầu thủ")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Sắp xếp danh sách cầu thủ")
        print("7. Thống kê cầu thủ theo danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Hiển thị cầu thủ nhiều và ít thành tích nhất")
        print("10. Thoát")

        chon = input("Chọn chức năng: ")

        if chon == "1":
            hien_thi(players)
        elif chon == "2":
            them_moi(players)
        elif chon == "3":
            cap_nhat(players)
        elif chon == "4":
            xoa(players)
        elif chon == "5":
            tim_kiem(players)
        elif chon == "6":
            sap_xep(players)
        elif chon == "7":
            thong_ke_danh_hieu(players)
        elif chon == "8":
            thong_ke_so_luong(players)
        elif chon == "9":
            nhieu_it_nhat(players)
        elif chon == "10":
            print("Thoát chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")


menu()