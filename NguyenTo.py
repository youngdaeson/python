def ktNgTo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    print("Danh sach cac so nguyen to tu 1 - 99:")
    for i in range(100):
        if ktNgTo(i):
            print(i, sep=" ", end=" ")