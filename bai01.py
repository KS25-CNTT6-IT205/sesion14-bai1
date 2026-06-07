# (1) Phân tích lỗi theo yêu cầu
# Câu 1: Quan sát dòng gọi hàm calculate_final_price(100000, 15000, 0.1).
# - Theo định nghĩa (price, discount, shipping_fee):
#   + 100000 → price (đúng).
#   + 15000 → discount (sai, lẽ ra phải là 0.1).
#   + 0.1 → shipping_fee (sai, lẽ ra phải là 15000).
#
# Câu 2: Việc gán sai tham số dẫn đến công thức:
# total = 100000 - (100000 * 15000) + 0.1
# = 100000 - 1,500,000,000 + 0.1 = -1,499,999,899.9
# → Kết quả âm khổng lồ.
#
# Câu 3: Vì sao final_payment = order_total + 5000 gây TypeError?
# - order_total = None (do hàm không có return).
# - None + 5000 → không hợp lệ → TypeError.
#
# Câu 4: Biến order_total đang mang giá trị gì? Tại sao?
# - order_total = None, vì hàm chỉ print mà không return.
#
# Câu 5: Sự khác biệt giữa print(total) và return total?
# - print(total): chỉ hiển thị ra màn hình, không trả kết quả cho biến bên ngoài.
# - return total: trả về giá trị để biến bên ngoài lưu trữ và tiếp tục tính toán.
#
# Câu 6: Cần sửa hàm calculate_final_price như thế nào?
# - Truyền đúng thứ tự tham số (price, discount, shipping_fee).
# - Dùng return total thay vì print để trả về kết quả.

# (2) Sửa code

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total  # Trả về kết quả để dùng tiếp

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)
