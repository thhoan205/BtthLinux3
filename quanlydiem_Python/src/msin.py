import csv

def doc_du_lieu():
    danh_sach = []

    try:
        with open("data/sinhvien.csv", "r", encoding="utf-8-sig") as file:

            # Bo qua cac dong trong trong file CSV
            cac_dong = (dong for dong in file if dong.strip())

            reader = csv.DictReader(cac_dong)

            for row in reader:
                try:
                    # Chuan hoa ten cot
                    sv = {
                        str(k).strip().lower(): v.strip()
                        for k, v in row.items()
                        if k is not None and v is not None
                    }

                    diem_python = float(sv["diem_python"])
                    diem_csdl = float(sv["diem_csdl"])

                    if not (0 <= diem_python <= 10 and
                            0 <= diem_csdl <= 10):
                        print("Loi: Diem phai tu 0 den 10!")
                        continue

                    sv["diem_python"] = diem_python
                    sv["diem_csdl"] = diem_csdl

                    danh_sach.append(sv)

                except (ValueError, KeyError):
                    print("Loi: Du lieu diem khong hop le!")

    except FileNotFoundError:
        print("Khong tim thay file sinhvien.csv!")

    return danh_sach
