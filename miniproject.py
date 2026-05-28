laptop = 0
phone = 0
tablet = 0

while True:
    print("---MENU---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình.")
    choice = int(input("Nhập lựa chọn của bạn: "))
    
    if choice == 1:
        print(f"Số lượng tồn kho Laptop({laptop}): ", end = "")
        for i in range(laptop):
            print("*", end= "")
        print()

        print(f"Số lượng tồn kho Phone:({phone}) ", end = "")
        for i in range(phone):
            print("*", end= "")
        print()

        print(f"Số lượng tồn kho Tablet:({tablet}) ", end = "")
        for i in range(tablet):
            print("*", end= "")
        print()

        print("Hoàn thành thao tác.") 
    
    elif choice == 2:
        category = 0
        devices = 0
        while True:
            category = int(input("Chọn mặt hàng muốn nhập (1-Laptop, 2-Phone, 3-Tablet): "))
            devices = int(input("Điền số lượng hàng: "))
            if (category < 1 or category > 3) or devices <= 0:
                print("Dữ liệu không hợp lệ")
            elif category == 1:
                laptop += devices
                break
            elif category == 2:
                phone += devices
                break
            elif category == 3:
                tablet += devices
                break

        print("Hoàn thành thao tác.") 

    elif choice == 3:
        category = 0
        devices = 0
        while True:
            category = int(input("Chọn mặt hàng muốn xuất (1-Laptop, 2-Phone, 3-Tablet): "))
            devices = int(input("Điền số lượng hàng: "))
            if (category < 1 or category > 3) or devices <= 0:
                print("Dữ liệu không hợp lệ")
            elif category == 1:
                if devices > laptop:
                    print("Không đủ hàng")
                    continue
                laptop -= devices
                break
            elif category == 2:
                if devices > phone:
                    print("Không đủ hàng")
                    continue
                phone -= devices
                break
            elif category == 3:
                if devices > tablet:
                    print("Không đủ hàng")
                    continue
                tablet -= devices
                break

        print("Hoàn thành thao tác.") 

    elif choice == 4:
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

        print("Hoàn thành thao tác.") 

    elif choice == 5:
        print("Thoát chương trình...")
        break
    
    else:
        print("Thao tác không hợp lệ, vui lòng nhập lại")