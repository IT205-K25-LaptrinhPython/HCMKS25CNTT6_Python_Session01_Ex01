# Phân tích lỗi
# *Dò luồng thực thi (Trace code):
# Ở các dòng 2, 3 và 4: Chương trình đã làm đúng nhiệm vụ thu thập dữ liệu và lưu vào 3 biến: name_patient (kiểu chuỗi),
# age (kiểu số nguyên), và symptom (kiểu chuỗi).
# Ở các dòng 7, 8 và 9: Lệnh print() được gọi để xuất thông tin, nhưng các biến truyền vào lại bị xáo trộn vị trí.
# *Vì sao chương trình không bị crash nhưng dữ liệu in ra sai?
# Trong Python, hàm print() có thể tiếp nhận và in ra màn hình hầu hết mọi kiểu dữ liệu. 
# Nó không kiểm tra xem nội dung của biến đó có ý nghĩa khớp với chuỗi văn bản đứng trước nó hay không.
# Do đó, việc in một số nguyên cạnh dòng chữ "Triệu chứng:", hoặc in một chuỗi cạnh dòng 
# "Tên bệnh nhân:" hoàn toàn hợp lệ về mặt cú pháp và không vi phạm quy tắc kiểu dữ liệu lúc thực thi 
# . Hệ thống vẫn chạy trơn tru nhưng trả về kết quả vô nghĩa với người dùng.
# *Nguyên nhân cụ thể gây lỗi logic:
# Lỗi nằm hoàn toàn ở thao tác truyền tham số sai vào hàm print() ở khối xuất dữ liệu. Cụ thể:
# print('Tên bệnh nhân:', symptom) Gọi nhầm biến triệu chứng.
# print('Tuổi:', name_patient) Gọi nhầm biến tên bệnh nhân.
# print('Triệu chứng:', age) Gọi nhầm biến tuổi.

print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print('Triệu chứng:', symptom);