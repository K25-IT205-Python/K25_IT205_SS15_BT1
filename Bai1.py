# Phân tích lỗi:
# 1. Khi gọi hàm calculate_final_price(100000, 15000, 0.1):
#    - 15000 gán cho discount (sai, lẽ ra phải là 0.1).
#    - 0.1 gán cho shipping_fee (sai, lẽ ra phải là 15000).
# 2. Công thức bị sai: total = 100000 - (100000 * 15000) + 0.1 → ra số âm khổng lồ.
# 3. Hàm chỉ dùng print() mà không return → order_total = None.
# 4. final_payment = order_total + 5000 gây TypeError vì None + int.
# 5. Khác biệt: print() chỉ hiển thị ra màn hình, return mới trả về giá trị để tính tiếp.
# 6. Cách sửa: truyền đúng thứ tự tham số và dùng return thay vì print.

# Sửa code :
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)