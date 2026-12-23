P = float(input("Nhập số tiền gửi vào: "))
r = float(input("Nhập lãi suất: "))
n = int(input("Nhập số năm: "))

A = int(P * (1 + r / 100) ** n )

lai = A - P

print("Số tiền nhận được:", format(A, ",").replace(",", ".") + " VND")
print("Số tiền lãi:", format(lai, ",").replace(",", ".") + " VND")