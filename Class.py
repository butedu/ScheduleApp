class GiangVien:
    def __init__(self, id, ten, ngay_ban=None):
        self.id = id
        self.ten = ten
        self.so_buoi = 0  # Số buổi giảng viên đã coi thi
        self.phong_da_coi = set()  # Các phòng giảng viên đã coi thi
        self.ngay_ban = ngay_ban if ngay_ban else []  # Lịch bận của giảng viên

    def __repr__(self):
        return f"GiangVien(id={self.id}, ten='{self.ten}', so_buoi={self.so_buoi}, ngay_ban={self.ngay_ban})"
class PhongThi:
    def __init__(self, id):
        self.id = id

    def __repr__(self):
        return f"PhongThi(id={self.id})"

class BuoiThi:
    def __init__(self, ngay, thoi_gian, phong_thi, ngay_thi=None, ghi_chu=""):
        self.ngay = ngay  # Thứ tự ngày (1 đến 14)
        self.thoi_gian = thoi_gian  # 'Sáng' hoặc 'Chiều'
        self.phong_thi = phong_thi
        self.giam_thi = []  # Danh sách giảng viên coi thi cho buổi này
        self.ngay_thi = ngay_thi  # Ngày thi cụ thể, định dạng 'yyyy-mm-dd'
        self.ghi_chu = ghi_chu  # Thêm thuộc tính ghi chú

    def __repr__(self):
        return f"BuoiThi(ngay={self.ngay}, thoi_gian='{self.thoi_gian}', phong_thi={self.phong_thi}, ngay_thi='{self.ngay_thi}', ghi_chu='{self.ghi_chu}')"

class Scheduler:
    def __init__(self):
        self.giang_vien = []
        self.phong_thi = []
        self.buoi_thi = []
        self.constraints = {
            "max_per_day": 1,
            "pair_limit": 1,
            "unique_room_per_gv": True,
            "max_diff_sessions": 1
        }

    def __repr__(self):
        return f"Scheduler(giang_vien={self.giang_vien}, phong_thi={self.phong_thi}, buoi_thi={self.buoi_thi})"