# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng (Nhận vào điểm hiện tại và điểm mới)
def add_reward_points(current_points, points_earned):
    print(f"Đã cộng thêm {points_earned} điểm.")
    
    # Tính toán và trả về (return) kết quả mới
    new_total = current_points + points_earned
    return new_total

# Gọi hàm: Truyền điểm hiện tại (100) và điểm thưởng (50) vào hàm.
# Lấy kết quả trả về từ hàm và gán ngược lại (cập nhật) cho biến total_points
total_points = add_reward_points(total_points, 50)

# In ra kết quả cuối cùng
print(f"Tổng điểm hiện tại của khách hàng: {total_points}")