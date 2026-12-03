import csv
import os


# Ham doc du lieu sinh vien tu file CSV
def doc_du_lieu(duong_dan):
    danh_sach = []

    try:
        with open(duong_dan, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for dong in reader:
                try:
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])

                    # Kiem tra diem hop le
                    if not (0 <= diem_python <= 10):
                        raise ValueError("Diem Python khong hop le")

                    if not (0 <= diem_csdl <= 10):
                        raise ValueError("Diem CSDL khong hop le")

                    sinh_vien = {
                        "ma_sv": dong["ma_sv"],
                        "ho_ten": dong["ho_ten"],
                        "diem_python": diem_python,
                        "diem_cSDL": diem_csdl
                    }

                    danh_sach.append(sinh_vien)

                except (ValueError, KeyError) as e:
                    print(f"Du lieu khong hop le: {dong}. Loi: {e}")

    except FileNotFoundError:
        print("Loi: Khong tim thay tep du lieu!")
    except OSError as e:
        print(f"Loi khi doc tep: {e}")

    return danh_sach


# Ham tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


# Ham xep loai sinh vien
def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


# Ham hien thi danh sach sinh vien
def hien_thi_danh_sach(danh_sach):
    print("\n" + "=" * 95)
    print("                 CHUONG TRINH QUAN LY DIEM SINH VIEN")
    print("=" * 95)

    print(
        f"{'Ma SV':<10}"
        f"{'Ho ten':<20}"
        f"{'Diem Python':<15}"
        f"{'Diem CSDL':<15}"
        f"{'Diem TB':<12}"
        f"{'Xep loai':<15}"
    )

    print("-" * 95)

    for sv in danh_sach:
        diem_tb = tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_cSDL"]
        )

        print(
            f"{sv['ma_sv']:<10}"
            f"{sv['ho_ten']:<20}"
            f"{sv['diem_python']:<15.1f}"
            f"{sv['diem_cSDL']:<15.1f}"
            f"{diem_tb:<12.2f}"
            f"{xep_loai(diem_tb):<15}"
        )

    print("=" * 95)


# Ham tim sinh vien co diem trung binh cao nhat
def tim_sinh_vien_cao_nhat(danh_sach):
    if not danh_sach:
        print("\nKhong co du lieu sinh vien de tim kiem!")
        return

    sinh_vien_max = max(
        danh_sach,
        key=lambda sv: tinh_diem_trung_binh(
            sv["diem_python"],
            sv["diem_cSDL"]
        )
    )

    diem_max = tinh_diem_trung_binh(
        sinh_vien_max["diem_python"],
        sinh_vien_max["diem_cSDL"]
    )

    print("\n===== SINH VIEN CO DIEM TRUNG BINH CAO NHAT =====")
    print("Ma sinh vien:", sinh_vien_max["ma_sv"])
    print("Ho ten:", sinh_vien_max["ho_ten"])
    print("Diem Python:", sinh_vien_max["diem_python"])
    print("Diem CSDL:", sinh_vien_max["diem_cSDL"])
    print("Diem trung binh:", f"{diem_max:.2f}")
    print("Xep loai:", xep_loai(diem_max))


# Ham main dieu khien chuong trinh
def main():
    # Duong dan den tep CSV
    thu_muc_du_an = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    duong_dan = os.path.join(
        thu_muc_du_an,
        "data",
        "sinhvien.csv"
    )

    # Doc du lieu
    danh_sach = doc_du_lieu(duong_dan)

    if not danh_sach:
        print("Khong co du lieu sinh vien de hien thi!")
        return

    # Hien thi danh sach
    hien_thi_danh_sach(danh_sach)

    # Tim sinh vien co diem cao nhat
    tim_sinh_vien_cao_nhat(danh_sach)


# Chay chuong trinh
if __name__ == "__main__":
    main()
