# Phân tích lỗi 
# câu 1 : Loại biến của total_points ở dòng 2
# Nằm hoàn toán bên ngoài tất cả các khối lệnh (block) hay def . Do đó , bất kỳ vị trí nào trong chương trình cũng có thể nhìn và truy cập để đọc giá trị của nó 
# Câu 2 : Giải thích lỗi UnboundLocalError
#" Biến cục 'total_points' đã được tham chiếu (sử dụng) trước khi nó được gán giá trị"
# Vế phải . của dấu = trước (total_points + points_earend). tại thời điểm này, biến cục bộ total_points vừa được "Đăng ký tên" chưa hề được gán cho một giá trị khởi tạo này. Do đó không biết lấy số này ở đâu 
# Câu 3 : Khả năng chỉ đọc biến cục bộ 
# Ví dụ : print (total_points) bên trong hàm mà không thực hiện pháp gán = , chương trình sẽ không bị lỗi 
# Python cho phép các hàm tự do do đọc được giá trị của biến toàn cục . Chỉ khi chỉnh sửa của nó thông qua phép gán thì lỗi scope mới xảy ra

# Câu 4 : Cách sửa 1 (Sử dụng từ khóa)
# Từ khóa giúp thông báo cho Python biết ta muốn chỉnh sửa biến toàn cục bên ngoài mà không cần tạo biến cục bộ mới là global 
# Dòng lệnh cần thêm vào ngày đầu hàm 
# global total_points 

# Câu 5 : Cách sửa 2 
# Một hàm tốt (Pure Function) nên độc lập và hạn chế can thiệp trực tiếp vào các biến bên ngoài hệ thống. Chúng ta nên truyền tổng điểm cũ vào hàm như một tham số, tính toán xong rồi dùng lệnh return để trả về giá trị tổng điểm mới. Sau đó ở ngoài hàm, ta mới cập nhật biến toàn cục bằng kết quả trả về đó.

total_points = 100
def add_reward_points(current_points,points_earned):
    new_total = current_points + points_earned
    print ("Đã cộng thêm ",points_earned,"điểm.")
    return new_total

total_points = add_reward_points(total_points,50)

print ("Tổng điểm hiện tại của khách hàng:",total_points)
