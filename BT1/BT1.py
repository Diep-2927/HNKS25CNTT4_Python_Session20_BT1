tournament_data = [
    ("Faker", "10", "2", "8"),      
    ("ShowMaker", "15", "0", "10"),  
    ("Chovy", "12", "ba", "5")       
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Hàm chuyên trách tính toán chỉ số KDA.
    Ném ra ZeroDivisionError nếu deaths = 0 để hàm gọi xử lý logic nghiệp vụ.
    """
    if deaths == 0:
        raise ZeroDivisionError
    return (kills + assists) / deaths


def process_tournament_kda(player_records):
    """
    Hàm duyệt danh sách, xử lý ngoại lệ và hiển thị kết quả.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_data in player_records:
        name, kills_str, deaths_str, assists_str = player_data
        
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

process_tournament_kda(tournament_data)