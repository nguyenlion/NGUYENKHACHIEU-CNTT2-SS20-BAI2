# Lỗi logic: Chia cho 0 gây ra ZeroDivisionError
# Lỗi dữ liệu: Chuỗi không phải số gây ra ValueError khi dùng int()
# Thiếu kiểm soát: Không dùng try-except nên chương trình dễ bị dừng khi gặp lỗi

player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_rewards(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        try:
            # Lấy dữ liệu
            name = record[0]
            matches = record[1]
            mmr = int(record[2])
            # Tính thưởng
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
        except IndexError:
            # Thiếu dữ liệu
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            # Dữ liệu MMR không hợp lệ
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

# Chạy hệ thống
process_rewards(player_records)