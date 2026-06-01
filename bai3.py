# Input : room_count (int): số lượng phòng học cần kiểm tra

#   row_count (int): số hàng ghế.
#   seat_count (int): số ghế trên mỗi hàng.
# Output: Nếu số lượng phòng không hợp lệ:
#       =>Số lượng phòng học không hợp lệ và kết thúc chương trình
#   Nếu dữ liệu của một phòng không hợp lệ:
#       => dữ liệu phòng học không hợp lệ Bỏ qua phòng này và chuyển sang phòng tiếp theo
#   Nếu phòng quá lớn: 
#       => Phòng quá lớn Dừng nhập dữ liệu và kết thúc chương trình
#   Với phòng hợp lệ: in sơ đồ chỗ ngồi

# giải pháp kiểm tra số lượng phòng nếu room_count <= 0:
#   =>Thông báo lỗi và Kết thúc chương trình
# Duyệt từng phòng :sử dụng vòng lặp:
# Đối với mỗi phòng:Nhập số hàng ghế,Nhập số ghế trên mỗi hàng
#   Trường hợp không hợp lệ: row_count <= 0 or seat_count <= 0
#       =>Thông báo lỗi và bỏ qua phòng bằng continue
#   Trường hợp quá lớn:
#   =>Thông báo lỗi và dừng chương trình bằng break
#   Trường hợp hợp lệ :sử dụng vòng lặp lồng nhau để in sơ đồ

# Pseudocode :
# Nhập room_count:nếu room_count <= 0 => In "Số lượng phòng học không hợp lệ" và Kết thúc

# Lặp từ phòng 1 đến room_count
#   Nhập row_count
#   Nhập seat_count
#       Nếu row_count <= 0 hoặc seat_count <= 0
#           In thông báo bỏ qua phòng
#           Continue

#       Nếu row_count > 10 hoặc seat_count > 10
#           In thông báo phòng quá lớn
#           Break

#   Lặp row_count lần
#       In seat_count dấu *

room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\n--- Phòng học {room} ---")

        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế trên mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("Sơ đồ chỗ ngồi:")
        for row in range(row_count):
            print("*" * seat_count)