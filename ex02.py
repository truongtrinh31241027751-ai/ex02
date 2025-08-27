import random
def doan_so():
    tien = 100
    print("=== TRÒ CHƠI ĐOÁN SỐ ===")
    while tien >= 5:
        print(f"\nBạn có {tien}$")
        if input("Chơi? (co/khong): ") != 'co': break
        tien -= 5
        muc = input("Chọn mức: de(10) vua(6) kho(3): ").lower()
        so_lan = 10 if muc=='de' else 6 if muc=='vua' else 3
        so = random.randint(1,100)
        for i in range(so_lan):
            doan = int(input(f"Lần {i+1}/{so_lan}, đoán số 1-100: "))
            if doan == so:
                print("Đúng! Bạn thắng.")
                break
            print("Thấp hơn!" if doan < so else "Cao hơn!")
        else:
            print(f"Thua! Số đúng: {so}")
    print(f"Kết thúc! Còn {tien}$")
    return tien
print("Chào mừng bạn đến với trò chơi tài xỉu!")
def tai_xiu(tien):
    print("=== TRÒ CHƠI TÀI/XỈU ===")
    thang = thua = 0
    while tien > 0:
        print(f"\nBạn có {tien}$")
        cuoc = int(input("Cược: "))
        if cuoc <=0 or cuoc>tien: 
            print("Cược không hợp lệ"); continue
        du_doan = input("Đoán tai (tổng>5) hay xiu (tổng<=5): ").lower()
        x1,x2 = random.randint(1,6), random.randint(1,6)
        tong = x1+x2
        kq = 'tai' if tong>5 else 'xiu'
        print(f"Xúc xắc: {x1},{x2} (tổng {tong}) => {kq.upper()}")
        if du_doan == kq: 
            print("Bạn thắng!"); tien += cuoc; thang +=1
        else:
            print("Bạn thua!"); tien -= cuoc; thua +=1
        if tien<=0 or input("Chơi tiếp? (co/khong): ").lower()!='co': break
    print(f"\nCòn {tien}$ | Thắng {thang} - Thua {thua}")
so_tien = doan_so()
if input("\nChơi tiếp Tài/Xỉu? (co/khong): ").lower()=='co':
    tai_xiu(so_tien)
else:
    print("Kết thúc toàn bộ trò chơi.")
