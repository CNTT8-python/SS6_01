laptop = 0
phone = 0
tablet = 0

while True:
    print("----------------------------------")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình.")
    print("----------------------------------")
    
    user_choice = int(input("Nhập vào lựa chọn của bạn: "))
    
    if user_choice <= 0 or user_choice >= 6:
        print("Nhập sai, vui lòng nhập lại!!!")
        continue
    
    if user_choice == 5:
        print("Thoát chương trình...")
        break
    
    # Lựa chọn 1: Xem báo cáo tồn kho (Có vẽ biểu đồ bằng vòng lặp for)
    if user_choice == 1:
        print("--- BÁO CÁO TỒN KHO ---")
        
        # In cho Laptop
        print("Laptop (" + str(laptop) + "): ", end="")
        for i in range(laptop):
            print("*", end="")
        print() # Xuống dòng
        
        # In cho Phone
        print("Phone (" + str(phone) + "): ", end="")
        for i in range(phone):
            print("*", end="")
        print() # Xuống dòng
        
        # In cho Tablet
        print("Tablet (" + str(tablet) + "): ", end="")
        for i in range(tablet):
            print("*", end="")
        print() # Xuống dòng
        
    # Lựa chọn 2: Nhập kho
    elif user_choice == 2:
        while True:
            print("Bạn muốn nhập hàng nào:\n1. Laptop\n2. Phone\n3. Tablet.")
            user_input = int(input("Nhập lựa chọn của bạn: "))
            
            if user_input < 1 or user_input > 3:
                print("Lựa chọn không hợp lệ!!!")
                continue
            
            # Vòng lặp bắt lỗi số lượng âm
            while True:
                quantity = int(input("Nhập vào số lượng bạn muốn thêm: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break # Nhập đúng số lượng >= 0 thì thoát vòng lặp bắt lỗi
            
            if user_input == 1:
                laptop += quantity
                print("Đã nhập kho thành công cho Laptop.")
            elif user_input == 2:
                phone += quantity
                print("Đã nhập kho thành công cho Phone.")
            else:
                tablet += quantity
                print("Đã nhập kho thành công cho Tablet.")
                
            break # Thoát khỏi menu chọn hàng nhập kho
        
    # Lựa chọn 3: Xuất kho
    elif user_choice == 3:
        while True:
            print("Bạn muốn xuất hàng nào:\n1. Laptop\n2. Phone\n3. Tablet.")
            user_input = int(input("Nhập lựa chọn của bạn: "))
            
            if user_input < 1 or user_input > 3:
                print("Lựa chọn không hợp lệ!!!")
                continue
            
            # Vòng lặp bắt lỗi số lượng âm
            while True:
                quantity = int(input("Nhập vào số lượng bạn muốn xuất: "))
                if quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break # Nhập đúng số lượng >= 0 thì thoát vòng lặp bắt lỗi
            
            # Kiểm tra xem có đủ hàng để xuất không
            if user_input == 1:
                if quantity > laptop:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    laptop -= quantity
                    print("Đã xuất kho thành công cho Laptop.")
            elif user_input == 2:
                if quantity > phone:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    phone -= quantity
                    print("Đã xuất kho thành công cho Phone.")
            else:
                if quantity > tablet:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    tablet -= quantity
                    print("Đã xuất kho thành công cho Tablet.")
            
            break # Thoát khỏi menu chọn hàng xuất kho
        
    # Lựa chọn 4: Cảnh báo hàng tồn kho thấp
    elif user_choice == 4:
        print("--- CẢNH BÁO TỒN KHO THẤP ---")
        # Sử dụng các lệnh if độc lập đúng theo yêu cầu đề bài
        if laptop < 10:
            print("[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn " + str(laptop) + " sản phẩm)")
            
        if phone < 10:
            print("[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn " + str(phone) + " sản phẩm)")
            
        if tablet < 10:
            print("[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn " + str(tablet) + " sản phẩm)")