'''
1. Phân tích lỗi
    1.1. Nếu để thuộc tính points tự do (public), hậu quả đối với cơ sở dữ liệu và các phép toán cộng trừ điểm sau này là gì?
        điểm có thể âm, gây lỗi khi tính toán, các phép toán có thể trả về kết quả sai

    1.2. Khi ta che giấu points thành __points, người dùng không thể gán giá trị được nữa. Để tạo ra một "bộ lọc" kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points (ví dụ: bắt buộc phải là số int và >= 0), ta cần sử dụng Decorator nào của Python (Lesson 05)?
        ta dùng .setter để kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points

    1.3. Quan sát hàm is_eligible_for_voucher. Tại sao việc truyền tham số self vào hàm này lại bị coi là dư thừa và thiết kế tồi?
        vì is_eligible_for_voucher chỉ dùng xử lý tham số truyền vào không liên quan đến customer_name, point nên self vào hàm là dư thừa

    1.4. Để hàm is_eligible_for_voucher hoạt động như một hàm tiện ích độc lập (utility function) bên trong Class — tức là có thể gọi trực tiếp bằng MemberCard.is_eligible_for_voucher(250000) mà không cần tạo object — ta cần dùng Decorator nào? Sự khác biệt giữa Decorator này và @classmethod là gì?
        Để hàm is_eligible_for_voucher hoạt động như một hàm tiện ích độc lập ta dùng @staticmethod
        Điểm khác nhau giữa @staticmethod và @classmethod
            @staticmethod: là hàm tiện ích, nhận self
            @classmethod: thao tác với dữ liệu trong class, nhận cls
'''

# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points  # Lỗ hổng 1: Thuộc tính public, không có kiểm duyệt

    @property
    def points(self):
        return self.__points
    
    @points.setter
    def points(self, value):

        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        self.points += amount

    # Lỗ hổng 2: Hàm tiện ích nhưng lại bị ép phải dùng 'self'
    def is_eligible_for_voucher(self, bill_amount):
        return bill_amount >= 200000
    
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# --- KỊCH BẢN THAO TÁC LỖI CỦA THU NGÂN ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50 
# card1.points = "một trăm" (Sẽ gây crash hệ thống nếu chạy)

# 2. Thu ngân muốn kiểm tra nhanh một hóa đơn 250k có được tặng voucher không
# Phải gọi qua object card1 (rất vô lý vì hóa đơn này của một khách vãng lai)
result = MemberCard.is_eligible_for_voucher(250000) 

# Nếu thu ngân cố tình gọi trực tiếp từ Class sẽ bị lỗi TypeError:
# MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")