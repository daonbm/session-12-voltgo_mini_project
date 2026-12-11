"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _xu_ly_xe_den(tram):
    bien_so = input("Nhập biển số xe: ")
    pin = input("Nhập phần trăm pin (0-100): ")
    hang, bs = tram.xe_den(bien_so, pin)
    ten_hang = "ưu tiên" if hang == "uu_tien" else "thường"
    print(f"Đã xếp {bs} vào hàng {ten_hang}.")


def _xu_ly_goi_xe(tram):
    bs = tram.goi_xe()
    if bs is None:
        print("Không có xe nào đang chờ.")
    else:
        print(f"Mời xe {bs} vào trụ sạc.")


def _xu_ly_roi_hang(tram):
    bs = chuan_hoa_bien_so(input("Nhập biển số xe: "))
    if tram.roi_hang(bs):
        print(f"Xe {bs} đã rời hàng chờ.")
    else:
        print(f"Không tìm thấy xe {bs} trong hàng chờ.")


def _xu_ly_xem_hang(tram):
    uu_tien = tram.hang_uu_tien.to_list()
    thuong = tram.hang_thuong.to_list()
    print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
    print(f"Thường ({len(thuong)}): {noi(thuong)}")
    print(f"Gần đây: {noi(list(tram.gan_day))}")


def _xu_ly_dat_lich(lich):
    bs = chuan_hoa_bien_so(input("Nhập biển số xe: "))
    lich.dat_lich(bs)
    print(f"Đã đặt lịch cho {bs}.")


def _xu_ly_huy_lich(lich):
    bs = chuan_hoa_bien_so(input("Nhập biển số xe: "))
    if lich.huy_lich(bs):
        print(f"Đã huỷ lịch cho {bs}.")
    else:
        print(f"Không tìm thấy lịch của {bs}.")


def _xu_ly_hoan_tac(lich):
    bs = lich.hoan_tac()
    if bs is None:
        print("Không có thao tác để hoàn tác.")
    else:
        print(f"Đã hoàn tác thao tác của {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")


def _xu_ly_lam_lai(lich):
    bs = lich.lam_lai()
    if bs is None:
        print("Không có thao tác để làm lại.")
    else:
        print(f"Đã làm lại thao tác của {bs}.")
        print(f"Lịch sạc: {noi(lich.ds_lich)}")


def _xu_ly_tinh_tien():
    kwh_text = input("Nhập số kWh: ").strip()
    if "_" in kwh_text:
        raise ValueError("Số kWh phải là số nguyên không âm")
    try:
        kwh = int(kwh_text)
    except ValueError:
        raise ValueError("Số kWh phải là số nguyên không âm")
    so_tien = tien_sac(kwh)
    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}")


def _xu_ly_do_hieu_nang():
    ket_qua = do_goi_het([1000, 2000, 4000, 8000, 16000])
    print(f"{'n':>8} | {'list (ms)':>10} | {'LinkedQueue (ms)':>16} | {'deque (ms)':>10}")
    print("-" * 53)
    for n, ms_list, ms_linked, ms_deque in ket_qua:
        print(f"{n:>8} | {ms_list:>10.1f} | {ms_linked:>16.1f} | {ms_deque:>10.1f}")


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    chuc_nang = {
        "1": lambda: _xu_ly_xe_den(tram),
        "2": lambda: _xu_ly_goi_xe(tram),
        "3": lambda: _xu_ly_roi_hang(tram),
        "4": lambda: _xu_ly_xem_hang(tram),
        "5": lambda: _xu_ly_dat_lich(lich),
        "6": lambda: _xu_ly_huy_lich(lich),
        "7": lambda: _xu_ly_hoan_tac(lich),
        "8": lambda: _xu_ly_lam_lai(lich),
        "9": _xu_ly_tinh_tien,
        "10": _xu_ly_do_hieu_nang,
    }

    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        if chon == "0":
            print("Tạm biệt!")
            break

        hanh_dong = chuc_nang.get(chon)
        if hanh_dong is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        else:
            try:
                hanh_dong()
            except Exception as loi:
                print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
