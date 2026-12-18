from datetime import datetime

FILE = "quanlytien.out"


def doc_tien(s):
    s = s.lower().replace(".", "")
    if s.endswith("tr"):
        return int(float(s[:-2].replace(",", ".")) * 1000000)
    if s.endswith("k"):
        return int(float(s[:-1].replace(",", ".")) * 1000)
    return int(s)


def hien(n):
    return f"{n:,}".replace(",", ".") + "đ"


def doc_file():
    try:
        with open(FILE, encoding="utf-8") as f:
            return [d.strip().split("|") for d in f if d.strip()]
    except FileNotFoundError:
        return []


def ghi(loai, tien, ghichu):
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M}|{loai}|{tien}|{ghichu.replace('|', '/')}\n")


def so_du(ds):
    tong = 0
    for d in ds:
        if d[1] == "chi":
            tong -= int(d[2])
        else:
            tong += int(d[2])
    return tong


ds = doc_file()
if not ds:
    while True:
        try:
            n = doc_tien(input("Nhập số tiền hiện có: "))
            break
        except ValueError:
            print("Nhập lại số tiền")
    ghi("dau", n, "số dư ban đầu")
    ds = doc_file()

print("Số dư:", hien(so_du(ds)))
print("Lệnh: + tiền ghichu | - tiền ghichu | sodu | ls | thoat")

while True:
    cmd = input("> ").split(maxsplit=2)
    if not cmd:
        continue
    if cmd[0] in ("+", "-") and len(cmd) >= 2:
        try:
            tien = doc_tien(cmd[1])
        except ValueError:
            tien = 0
        if tien <= 0:
            print("Sai số tiền")
            continue
        ghi("thu" if cmd[0] == "+" else "chi", tien, cmd[2] if len(cmd) > 2 else "")
        ds = doc_file()
        print("Số dư:", hien(so_du(ds)))
    elif cmd[0] == "sodu":
        print("Số dư:", hien(so_du(ds)))
    elif cmd[0] == "ls":
        for d in ds[-20:]:
            print(d[0], d[1], hien(int(d[2])), d[3])
    elif cmd[0] == "thoat":
        break
    else:
        print("Không hiểu lệnh")
