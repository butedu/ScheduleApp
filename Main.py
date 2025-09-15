
import json
import tkinter as tk
from Class import *
from UI import *
from datetime import datetime, timedelta
import random
import math

#Thuật toán GA
def genetic_algorithm(giang_vien_list, phong_thi_list, lich_thi, max_generations=100, population_size=50):
    # Tạo cá thể ngẫu nhiên
    def create_individual(giang_vien_list, phong_thi_list, lich_thi):
        schedule = []
        for buoi in lich_thi:
            available_gv = [gv for gv in giang_vien_list if buoi.ngay not in gv.ngay_ban]
            
            # Lấy danh sách giảng viên chưa được phân công trong ngày
            assigned_today = {s['giam_thi'][0] for s in schedule if s['ngay'] == buoi.ngay}
            assigned_today.update({s['giam_thi'][1] for s in schedule if s['ngay'] == buoi.ngay})
            available_gv = [gv for gv in available_gv if gv.ten not in assigned_today]

            # Nếu không đủ giảng viên khả dụng, bỏ qua buổi thi này
            if len(available_gv) < 2:
                continue
            
            # Chọn ngẫu nhiên 2 giảng viên
            giam_thi = random.sample(available_gv, 2)
            schedule.append({
                "ngay": buoi.ngay,
                "buoi": buoi.thoi_gian,
                "phong": random.choice(phong_thi_list).id,
                "giam_thi": [giam_thi[0].ten, giam_thi[1].ten],
            })
        return schedule


    # Hàm fitness để đánh giá
    def fitness(individual):
        score = 0
        gv_counts = {gv.ten: 0 for gv in giang_vien_list}
        gv_daily_counts = {gv.ten: {} for gv in giang_vien_list}  # Theo dõi số buổi trong từng ngày

        for buoi in individual:
            gv_counts[buoi['giam_thi'][0]] += 1
            gv_counts[buoi['giam_thi'][1]] += 1
            
            # Tăng số lần coi thi trong ngày
            gv_daily_counts[buoi['giam_thi'][0]][buoi['ngay']] = gv_daily_counts[buoi['giam_thi'][0]].get(buoi['ngay'], 0) + 1
            gv_daily_counts[buoi['giam_thi'][1]][buoi['ngay']] = gv_daily_counts[buoi['giam_thi'][1]].get(buoi['ngay'], 0) + 1

        # Phạt nếu một giảng viên coi thi hơn 1 lần trong ngày
        for gv, days in gv_daily_counts.items():
            for count in days.values():
                if count > 1:
                    score -= 50 * (count - 1)

        # Phạt nếu số buổi giữa các giảng viên chênh lệch lớn
        max_buoi = max(gv_counts.values())
        min_buoi = min(gv_counts.values())
        score -= (max_buoi - min_buoi) * 10  # Phạt nếu chênh lệch cao

        return score

    # Hàm lai ghép và đột biến
    def crossover(parent1, parent2):
        split = len(parent1) // 2
        child = parent1[:split] + parent2[split:]
        return child

    def mutate(individual):
        if len(individual) > 0:
            random_buoi = random.choice(individual)
            random_buoi['phong'] = random.choice(phong_thi_list).id
        return individual

    # Khởi tạo quần thể
    population = [create_individual(giang_vien_list, phong_thi_list, lich_thi) for _ in range(population_size)]

    for generation in range(max_generations):
        population = sorted(population, key=fitness, reverse=True)[:population_size]
        next_population = []

        for i in range(len(population) // 2):
            parent1 = population[i]
            parent2 = population[len(population) - i - 1]
            child = mutate(crossover(parent1, parent2))
            next_population.append(child)

        population.extend(next_population)

    return sorted(population, key=fitness, reverse=True)[0]  # Trả về cá thể tốt nhất

#Thuật toán SA
def simulated_annealing(schedule, giang_vien_list, phong_thi_list, max_iterations=1000, initial_temperature=100):
    def mutate(individual):
        if len(individual) > 0:
            # Chọn một buổi ngẫu nhiên và thay đổi phòng thi
            random_buoi = random.choice(individual)
            random_buoi['phong'] = random.choice(phong_thi_list).id
        return individual

    def fitness(schedule):
        # Sử dụng hàm fitness đã sửa
        gv_counts = {gv.ten: 0 for gv in giang_vien_list}
        gv_daily_counts = {gv.ten: {} for gv in giang_vien_list}  # Theo dõi số buổi trong từng ngày

        for buoi in schedule:
            gv_counts[buoi['giam_thi'][0]] += 1
            gv_counts[buoi['giam_thi'][1]] += 1
            
            # Tăng số lần coi thi trong ngày
            gv_daily_counts[buoi['giam_thi'][0]][buoi['ngay']] = gv_daily_counts[buoi['giam_thi'][0]].get(buoi['ngay'], 0) + 1
            gv_daily_counts[buoi['giam_thi'][1]][buoi['ngay']] = gv_daily_counts[buoi['giam_thi'][1]].get(buoi['ngay'], 0) + 1

        # Phạt nếu một giảng viên coi thi hơn 1 lần trong ngày
        penalty = sum([50 * (count - 1) for gv, days in gv_daily_counts.items() for count in days.values() if count > 1])

        # Phạt nếu số buổi giữa các giảng viên chênh lệch lớn
        max_buoi = max(gv_counts.values())
        min_buoi = min(gv_counts.values())
        return -(max_buoi - min_buoi) * 10 - penalty

    current_schedule = schedule
    current_fitness = fitness(current_schedule)
    temperature = initial_temperature

    for _ in range(max_iterations):
        new_schedule = current_schedule.copy()
        mutate(new_schedule)
        new_fitness = fitness(new_schedule)

        if new_fitness > current_fitness or random.uniform(0, 1) < math.exp((new_fitness - current_fitness) / temperature):
            current_schedule = new_schedule
            current_fitness = new_fitness

        temperature *= 0.99  # Giảm nhiệt độ

    return current_schedule


def load_data_from_json(file_path):
    """Load dữ liệu giảng viên và phòng thi từ file JSON"""
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    
    giang_vien_list = [GiangVien(id=gv['id'], ten=gv['ten']) for gv in data['giang_vien']]
    phong_thi_list = [PhongThi(id=pt['id']) for pt in data['phong_thi']]
    
    return giang_vien_list, phong_thi_list

def create_schedule(giang_vien_list, phong_thi_list):
    """Tạo lịch thi với các ràng buộc cho 2 tuần đầu tháng 11"""
    schedule = []
    start_date = datetime(2024, 11, 1)

    for day in range(14):  # 14 ngày đầu tháng 11
        current_date = start_date + timedelta(days=day)
        ngay_thi_str = current_date.strftime("%Y-%m-%d")

        for thoi_gian in ['Sáng', 'Chiều']:
            for phong in phong_thi_list:
                buoi_thi = BuoiThi(ngay=day + 1, thoi_gian=thoi_gian, phong_thi=phong.id, ngay_thi=ngay_thi_str)
                
                # Chọn ngẫu nhiên 2 giảng viên để làm giám thị
                giang_vien = random.sample(giang_vien_list, 2)
                buoi_thi.giam_thi = [giang_vien[0].ten, giang_vien[1].ten]

                # Thêm ghi chú nếu cần
                buoi_thi.ghi_chu = ""

                # Thêm buổi thi vào lịch
                schedule.append(buoi_thi)
    
    return schedule

def main():
    # Đọc dữ liệu từ file JSON
    giang_vien_list, phong_thi_list = load_data_from_json("data.json")

    # Tạo lịch thi ngẫu nhiên
    schedule = create_schedule(giang_vien_list, phong_thi_list)

    # Áp dụng thuật toán GA để tối ưu hóa lịch thi ban đầu
    optimized_schedule_ga = genetic_algorithm(giang_vien_list, phong_thi_list, lich_thi=schedule)

    # Áp dụng thuật toán SA để tinh chỉnh kết quả từ GA
    optimized_schedule_sa = simulated_annealing(optimized_schedule_ga, giang_vien_list, phong_thi_list)

    # Chuyển đổi lịch thi thành dữ liệu có thể hiển thị trên giao diện
    schedule_data = []
    for buoi in optimized_schedule_sa:
        schedule_data.append({
            "Ngày": buoi['ngay'],
            "Buổi": buoi['buoi'],
            "Phòng": buoi['phong'],
            "Giám thị 1": buoi['giam_thi'][0],
            "Giám thị 2": buoi['giam_thi'][1],
            "Ghi chú": ""  # Nếu có thêm ghi chú, bạn có thể thêm vào
        })

    return schedule_data


if __name__ == "__main__":
    # Gọi hàm main để lấy dữ liệu
    schedule_data = main()
    
    # Khởi tạo giao diện Tkinter và hiển thị lịch thi
    root = tk.Tk()
    app = ScheduleApp(root, schedule_data)
    root.mainloop()
