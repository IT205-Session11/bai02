# PHÂN TÍCH LỖI
# Dictionary employee gồm những key nào?
# Trả lời: Gồm 4 key: "employee_id", "full_name", "department", và "status".
# Vì sao dòng employee_id = employee[0] gây lỗi? Dictionary có truy cập phần tử bằng index giống list không?
# Trả lời: Gồm 2 ý: Dòng này gây lỗi KeyError: 0 vì Python sẽ đi tìm một chiếc Khóa mang giá trị là số 0 trong Dictionary nhưng không thấy. Dictionary không truy cập bằng index số thứ tự giống như List mà bắt buộc phải truy cập thông qua tên Khóa (Key).
# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# Trả lời: Cần viết: employee["employee_id"]
# Vì sao dòng full_name = employee["name"] gây lỗi? Key đúng để lấy họ tên nhân viên là gì?
# Trả lời: Gây lỗi KeyError: 'name' vì trong Dictionary không tồn tại khóa nào tên là "name". Khóa đúng được khai báo ban đầu để lấy họ tên phải là "full_name".
# Vì sao dòng employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên? Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Trả lời: Dòng này không cập nhật đúng vì đã dùng sai tên Key. Lệnh này vô tình thực hiện thao tác Create (tạo mới một cặp key-value tên là "employee_status": "official"), trong khi khóa "status" cũ vẫn giữ nguyên giá trị "probation". Khóa đúng cần dùng để cập nhật là "status".
# Vì sao dòng employee.append("base_salary", 15000000) gây lỗi? Dictionary có phương thức append() không?
# Trả lời: Gây lỗi AttributeError vì Dictionary không có phương thức .append(). Phương thức này chỉ tồn tại duy nhất ở kiểu dữ liệu mảng tuyến tính như List.
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# Trả lời: Cần viết lệnh gán trực tiếp: employee["base_salary"] = 15000000
# Vì sao dòng del employee["team"] gây lỗi? Muốn xóa thông tin phòng ban, cần dùng key nào?
# Trả lời: Gây lỗi KeyError: 'team' vì hệ thống tìm không thấy khóa nào tên là "team" để xóa. Khóa chính xác lưu trữ phòng ban ban đầu là "department".

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)