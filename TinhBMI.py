
can_nang = float(input("Nhap can nang (kg): "))
chieu_cao = float(input("Nhap chieu cao (m): "))

if chieu_cao > 3:
    chieu_cao = chieu_cao / 100

bmi = can_nang / (chieu_cao ** 2)

if bmi < 18.5:
    loai = "Thieu can"
elif bmi < 23:
    loai = "Binh thuong"
elif bmi < 25:
    loai = "Thua can"
else:
    loai = "Beo phi"

print("BMI =", round(bmi, 2))
print("Phan loai:", loai)
