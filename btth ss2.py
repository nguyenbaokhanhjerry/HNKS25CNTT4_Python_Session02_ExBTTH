name = input("Nhập tên bệnh nhân: ")
year = int(input("Nhập năm sinh bệnh nhân: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám: "))

if not name or year < 1900 or year > 2026 or days_sick < 0 or body_temperature < 30 or body_temperature > 45 or medical_fee < 0:
    print("Thông tin không hợp lệ!")

age = 2026 - year
surcharge = 0.1 * medical_fee
sum = medical_fee + surcharge

if body_temperature > 39 and days_sick > 3:
    status = 'Nguy hiểm'
elif body_temperature > 38:
    status = 'Sốt cao'
elif body_temperature > 37.5:
    status = 'Sốt nhẹ'
else:
    status = 'Bình thường'

if status == 'Nguy hiểm':
    if age > 60:
        priority = 'Cấp cứu'
    else:
        priority = 'Ưu tiên cao'
else:
    priority = 'Bình thường'
cost_level = 'Cao' if sum > 500000 else 'Thấp'

print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name)
print('Tuổi:', age)
print('Nhiệt độ cơ thể:', body_temperature)
print('Số ngày bị bệnh:', days_sick)

print('Tình trạng bệnh:', status)
print('Mức ưu tiên:', priority)

print('Tổng chi phí sau khi cộng phụ phí:', sum)
print('Mức chi phí:', cost_level)

