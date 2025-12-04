import csv
import os
import matplotlib.pyplot as plt

FILE_CSV = "HN_ENG_KS23B_NguyenTheMinh_05/data.csv"
players = []


# Ham doc du lieu tu file CSV
def load_from_csv():
    if not os.path.exists(FILE_CSV):
        return
    with open(FILE_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            player = {
                "ma_ct": row["ma_ct"],
                "ten_ct": row["ten_ct"],
                "so_tran": int(row["so_tran"]),
                "ban_thang": int(row["ban_thang"]),
                "kien_tao": int(row["kien_tao"]),
                "diem_thanh_tich": int(row["diem_thanh_tich"]),
                "danh_hieu": row["danh_hieu"],
            }
            players.append(player)


# Ham luu du lieu vao file CSV
def save_to_csv():
    if not players:
        return
    with open(FILE_CSV, "w", encoding="utf-8", newline="") as f:
        fieldnames = [
            "ma_ct",
            "ten_ct",
            "so_tran",
            "ban_thang",
            "kien_tao",
            "diem_thanh_tich",
            "danh_hieu",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(players)


# Ham hien thi danh sach cau thu
def display_players(list_to_show=None):
    if list_to_show is None:
        list_to_show = players
    if not list_to_show:
        print("Danh sach rong.")
        return
    print(
        f"{'Ma CT':10} {'Ten CT':20} {'So tran':8} {'Ban thang':10} "
        f"{'Kien tao':9} {'Diem':6} {'Danh hieu':8}"
    )
    print("-" * 80)
    for p in list_to_show:
        print(
            f"{p['ma_ct']:<10} {p['ten_ct']:<20} {p['so_tran']:<8} "
            f"{p['ban_thang']:<10} {p['kien_tao']:<9} "
            f"{p['diem_thanh_tich']:<6} {p['danh_hieu']:<8}"
        )


# Hàm validate dữ liệu đầu vào cho cầu thủ
def input_int_non_negative(msg):
    while True:
        try:
            val = int(input(msg))
            if val < 0:
                print("Gia tri phai >= 0.")
                continue
            return val
        except ValueError:
            print("Vui long nhap so nguyen.")


# Hàm tính điểm thành tích và xếp hạng
def calc_score_and_rank(player):
    player["diem_thanh_tich"] = player["ban_thang"] * 2 + player["kien_tao"]
    score = player["diem_thanh_tich"]
    if score > 40:
        player["danh_hieu"] = "Vang"
    elif score > 20:
        player["danh_hieu"] = "Bac"
    else:
        player["danh_hieu"] = "Dong"


# Hàm thêm mới cầu thủ
def add_player():
    while True:
        player_id = input("Nhap ma cau thu: ").strip()
        if not player_id:
            print("Ma khong duoc rong.")
            continue
        if any(p["ma_ct"] == player_id for p in players):
            print("Ma bi trung, vui long nhap lai.")
            continue
        break

    name = input("Nhap ten cau thu: ").strip()
    matches = input_int_non_negative("Nhap so tran: ")
    goals = input_int_non_negative("Nhap so ban thang: ")
    assists = input_int_non_negative("Nhap so kien tao: ")

    player = {
        "ma_ct": player_id,
        "ten_ct": name,
        "so_tran": matches,
        "ban_thang": goals,
        "kien_tao": assists,
        "diem_thanh_tich": 0,
        "danh_hieu": "",
    }
    calc_score_and_rank(player)
    players.append(player)
    print("Da them cau thu thanh cong.")


# Hàm tìm cầu thủ theo mã
def find_player_by_id(player_id):
    for p in players:
        if p["ma_ct"] == player_id:
            return p
    return None


# Hàm cập nhật thông tin cầu thủ
def update_player():
    player_id = input("Nhap ma cau thu can cap nhat: ").strip()
    p = find_player_by_id(player_id)
    if not p:
        print("Khong tim thay cau thu.")
        return
    print("Thong tin hien tai:")
    display_players([p])

    goals = input_int_non_negative("Nhap lai so ban thang: ")
    assists = input_int_non_negative("Nhap lai so kien tao: ")

    p["ban_thang"] = goals
    p["kien_tao"] = assists
    calc_score_and_rank(p)
    print("Da cap nhat thanh cong.")


# Hàm xóa cầu thủ
def delete_player():
    player_id = input("Nhap ma cau thu can xoa: ").strip()
    p = find_player_by_id(player_id)
    if not p:
        print("Khong tim thay cau thu.")
        return
    confirm = input("Ban co chac muon xoa? (y/n): ").strip().lower()
    if confirm == "y":
        players.remove(p)
        print("Da xoa cau thu.")
    else:
        print("Huy xoa.")


# Hàm tím kiếm cầu thủ
def search_players():
    print("1. Tim theo ma cau thu")
    print("2. Tim theo ten")
    while True:
        choice = input("Chon kieu tim: ").strip()
        if choice in ("1", "2"):
            break
        print("Lua chon khong hop le, vui long nhap 1 hoac 2.")

    results = []
    if choice == "1":
        player_id = input("Nhap ma cau thu: ").strip()
        p = find_player_by_id(player_id)
        if p:
            results.append(p)
    else:
        keyword = input("Nhap ten cau thu: ").strip().lower()
        results = [p for p in players if keyword in p["ten_ct"].lower()]

    if results:
        print("Ket qua tim kiem:")
        display_players(results)
    else:
        print("Khong tim thay cau thu phu hop.")


# Hàm sắp xếp danh sách cầu thủ
def sort_players():
    print("1. Sap xep theo diem thanh tich giam dan")
    print("2. Sap xep theo so ban thang giam dan")
    while True:
        choice = input("Chon kieu sap xep: ").strip()
        if choice in ("1", "2"):
            break
        print("Lua chon khong hop le, vui long nhap 1 hoac 2.")

    if choice == "1":
        players.sort(key=lambda p: p["diem_thanh_tich"], reverse=True)
    else:
        players.sort(key=lambda p: p["ban_thang"], reverse=True)
    print("Da sap xep danh sach.")
    display_players()


# Hàm thống kê cầu thủ theo danh hiệu
def stats_by_rank():
    gold = sum(1 for p in players if p["danh_hieu"] == "Vang")
    silver = sum(1 for p in players if p["danh_hieu"] == "Bac")
    bronze = sum(1 for p in players if p["danh_hieu"] == "Dong")
    print("Thong ke danh hieu:")
    print(f"Vang : {gold}")
    print(f"Bac  : {silver}")
    print(f"Dong : {bronze}")
    return gold, silver, bronze


# Hàm vẽ biểu đồ pie danh hiệu
def draw_pie_chart():
    gold, silver, bronze = stats_by_rank()
    total = gold + silver + bronze
    if total == 0:
        print("Khong co du lieu de ve bieu do.")
        return
    labels = ["Vang", "Bac", "Dong"]
    sizes = [gold, silver, bronze]
    colors = ["gold", "silver", "peru"]

    plt.figure()
    plt.title("Thong ke danh hieu cau thu")
    plt.pie(
        sizes, labels=labels, autopct="%1.1f%%", colors=colors, startangle=90
    )
    plt.axis("equal")
    plt.show()


def show_menu():
    load_from_csv()
    while True:
        print("\n===== MENU QUAN LY CAU THU =====")
        print("1. Hien thi danh sach cau thu")
        print("2. Them moi cau thu")
        print("3. Cap nhat thong tin cau thu")
        print("4. Xoa cau thu")
        print("5. Tim kiem cau thu")
        print("6. Sap xep danh sach cau thu")
        print("7. Thong ke cau thu theo danh hieu")
        print("8. Ve bieu do pie danh hieu")
        print("9. Luu vao file CSV")
        print("0. Thoat")
        choice = input("Chon chuc nang (0-9): ").strip()

        if choice == "1":
            display_players()
        elif choice == "2":
            add_player()
        elif choice == "3":
            update_player()
        elif choice == "4":
            delete_player()
        elif choice == "5":
            search_players()
        elif choice == "6":
            sort_players()
        elif choice == "7":
            stats_by_rank()
        elif choice == "8":
            draw_pie_chart()
        elif choice == "9":
            save_to_csv()
            print("Da luu du lieu vao file CSV.")
        elif choice == "0":
            print("Da luu du lieu va thoat chuong trinh.")
            break
        else:
            print("Lua chon khong hop le, vui long thu lai.")


show_menu()
