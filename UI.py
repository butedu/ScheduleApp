import tkinter as tk
from tkinter import ttk, messagebox
import json

class ScheduleApp:
    def __init__(self, root, schedule):
        self.root = root
        self.schedule = schedule
        self.root.geometry("1200x700")  # Đặt kích thước cửa sổ chính
        self.root.configure(bg="#f0f0f0")  # Màu nền
        self.setup_ui()

    def setup_ui(self):
        self.root.title("Lịch Coi Thi Giảng Viên - 2 Tuần Đầu Tháng 11")

        # Tạo khung cho bảng lịch thi
        table_frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief="ridge")
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Tạo style cho Treeview
        style = ttk.Style(self.root)
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#d9d9d9")  # Tiêu đề
        style.configure("Treeview", rowheight=30, font=("Arial", 10))  # Font và chiều cao hàng
        style.map("Treeview", background=[("selected", "#347083")])  # Màu khi chọn

        # Tạo bảng hiển thị lịch coi thi
        columns = ("Ngay", "Buoi", "Phong", "GiangVien1", "GiangVien2", "GhiChu")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", style="Treeview")
        self.tree.heading("Ngay", text="Ngày")
        self.tree.column("Ngay", width=120, anchor="center")
        self.tree.heading("Buoi", text="Buổi")
        self.tree.column("Buoi", width=100, anchor="center")
        self.tree.heading("Phong", text="Phòng")
        self.tree.column("Phong", width=100, anchor="center")
        self.tree.heading("GiangVien1", text="Giám thị 1")
        self.tree.column("GiangVien1", width=200, anchor="w")
        self.tree.heading("GiangVien2", text="Giám thị 2")
        self.tree.column("GiangVien2", width=200, anchor="w")
        self.tree.heading("GhiChu", text="Ghi chú")
        self.tree.column("GhiChu", width=300, anchor="w")

        # Thêm thanh cuộn dọc
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        # Tạo khung cho các nút điều khiển
        control_frame = tk.Frame(self.root, bg="#f0f0f0")
        control_frame.pack(fill="x", padx=10, pady=5)

        # Nút tải lịch thi
        self.load_button = tk.Button(control_frame, text="Tải Lịch Coi Thi", command=self.load_schedule,
                                     font=("Arial", 12), bg="#4caf50", fg="#ffffff", bd=0, padx=20, pady=5)
        self.load_button.pack(side="left", padx=10)

        # Nút lưu lịch thi
        self.save_button = tk.Button(control_frame, text="Lưu Lịch Thi", command=self.save_schedule,
                                     font=("Arial", 12), bg="#2196f3", fg="#ffffff", bd=0, padx=20, pady=5)
        self.save_button.pack(side="left", padx=10)

        # Nút tìm kiếm
        self.search_button = tk.Button(control_frame, text="Tìm kiếm", command=self.search_schedule,
                                       font=("Arial", 12), bg="#ff9800", fg="#ffffff", bd=0, padx=20, pady=5)
        self.search_button.pack(side="right", padx=10)

        # Nhập tên giảng viên để tìm kiếm
        self.search_entry = tk.Entry(control_frame, width=30, font=("Arial", 12))
        self.search_entry.pack(side="right", padx=10)

        self.search_label = tk.Label(control_frame, text="Tìm kiếm theo tên giảng viên:",
                                     font=("Arial", 12), bg="#f0f0f0")
        self.search_label.pack(side="right", padx=10)

    def load_schedule(self):
        """Tải lịch thi từ file JSON hoặc tạo lịch mới."""
        try:
            with open("lichthi.json", "r", encoding="utf-8") as file:
                schedule_data = json.load(file)

            # Xóa dữ liệu cũ
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Hiển thị dữ liệu mới
            for index, buoi in enumerate(schedule_data):
                tag = "evenrow" if index % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=(
                    buoi["Ngày"], buoi["Buổi"], buoi["Phòng"],
                    buoi["Giám thị 1"], buoi["Giám thị 2"], buoi["Ghi chú"]
                ), tags=(tag,))

            # Cấu hình màu sắc cho các tag
            self.tree.tag_configure("evenrow", background="#f5f5f5")
            self.tree.tag_configure("oddrow", background="#e0e0e0")

            messagebox.showinfo("Thông báo", "Lịch thi đã được tải thành công!")
        except FileNotFoundError:
            messagebox.showerror("Lỗi", "File lichthi.json không tồn tại!")

    def save_schedule(self):
        """Lưu lịch thi hiện tại xuống file lichthi.json."""
        schedule_data = []

        # Lấy dữ liệu từ Treeview
        for row in self.tree.get_children():
            values = self.tree.item(row, "values")
            schedule_data.append({
                "Ngày": values[0],
                "Buổi": values[1],
                "Phòng": values[2],
                "Giám thị 1": values[3],
                "Giám thị 2": values[4],
                "Ghi chú": values[5]
            })

        # Lưu xuống file lichthi.json
        with open("lichthi.json", "w", encoding="utf-8") as file:
            json.dump(schedule_data, file, ensure_ascii=False, indent=4)

        # Hiển thị thông báo
        tk.messagebox.showinfo("Lưu Lịch Thi", "Lịch thi đã được lưu thành công vào file lichthi.json")

    def search_schedule(self):
        """Tìm kiếm lịch thi theo tên giảng viên trong file lichthi.json."""
        search_name = self.search_entry.get().strip()
        if not search_name:
            tk.messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên giảng viên cần tìm!")
            return

        try:
            with open("lichthi.json", "r", encoding="utf-8") as file:
                schedule_data = json.load(file)

            # Lọc lịch thi theo tên giảng viên
            filtered_schedule = [
                entry for entry in schedule_data 
                if search_name.lower() in entry["Giám thị 1"].lower() or search_name.lower() in entry["Giám thị 2"].lower()
            ]

            # Xóa dữ liệu cũ trong Treeview
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Hiển thị kết quả tìm kiếm
            for index, entry in enumerate(filtered_schedule):
                tag = "evenrow" if index % 2 == 0 else "oddrow"
                self.tree.insert("", "end", values=(
                    entry["Ngày"], entry["Buổi"], entry["Phòng"],
                    entry["Giám thị 1"], entry["Giám thị 2"], entry["Ghi chú"]
                ), tags=(tag,))

            if not filtered_schedule:
                tk.messagebox.showinfo("Kết quả", "Không tìm thấy lịch thi cho giảng viên: " + search_name)

        except FileNotFoundError:
            tk.messagebox.showerror("Lỗi", "File lichthi.json không tồn tại!")
        except json.JSONDecodeError:
            tk.messagebox.showerror("Lỗi", "Không thể đọc dữ liệu từ file lichthi.json!")
