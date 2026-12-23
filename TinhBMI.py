
can_nang = float(input("Nhập cân nặng (kg): "))
chieu_cao = float(input("Nhập chiều cao (m): "))

if chieu_cao > 3:
    chieu_cao = chieu_cao / 100

bmi = can_nang / (chieu_cao ** 2)

if bmi < 18.5:
    loai = "Thiếu cân"
elif bmi < 23:
    loai = "Bình thường"
elif bmi < 25:
    loai = "Thừa cân"
else:
    loai = "Béo phì"

print("BMI =", round(bmi, 2))
print("Phân loại:", loai)
