order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            if len(order_list) == 0:
                print("\nDanh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")
                for order, name in enumerate(order_list,1):
                    print(f"{order}. {name}")
                    
        case "2":
            search_code = input("\nNhập mã đơn hàng cần gán tài xế: ").strip().upper() 
            
            is_found = False
            found_index = -1
            
            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")
                if parts[0] == search_code:
                    is_found = True
                    found_index = i
                    break
            
            if not is_found:
                print("Không tìm thấy mã đơn hàng.")
            else:
                current_status = order_list[found_index].split(" - ")[1]
                
                if current_status == "PENDING":
                    order_list[found_index] = f"{search_code} - ASSIGNED"
                    print(f"Cập nhật thành công: Đơn hàng {search_code} đã được gán tài xế (ASSIGNED).")
                else:
                    print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                    
        case "3":
            search_code = input("\nNhập mã đơn hàng cần cập nhật trạng thái: ").strip().upper() 
            
            is_found = False
            found_index = -1
            
            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")
                if parts[0] == search_code:
                    is_found = True
                    found_index = i
                    break
                    
            if not is_found:
                print("Không tìm thấy mã đơn hàng.")
            else:
                current_status = order_list[found_index].split(" - ")[1]
                
                if current_status == "ASSIGNED":
                    order_list[found_index] = f"{search_code} - DELIVERING"
                    print(f"Cập nhật thành công: Đơn hàng {search_code} đang được giao (DELIVERING).")
                elif current_status == "DELIVERING":
                    order_list[found_index] = f"{search_code} - COMPLETED"
                    print(f"Cập nhật thành công: Đơn hàng {search_code} đã giao hoàn tất (COMPLETED).")
                elif current_status == "PENDING":
                    print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                elif current_status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                elif current_status == "CANCELLED":
                    print("Đơn hàng đã bị hủy, không thể cập nhật.")
                    
        case "4":
            search_code = input("\nNhập mã đơn hàng cần hủy: ").strip().upper() # Bẫy 1
            
            is_found = False
            found_index = -1
            
            for i in range(len(order_list)):
                parts = order_list[i].split(" - ")
                if parts[0] == search_code:
                    is_found = True
                    found_index = i
                    break
                    
            if not is_found:
                print("Không tìm thấy mã đơn hàng.")
            else:
                current_status = order_list[found_index].split(" - ")[1]
                
                if current_status == "PENDING" or current_status == "ASSIGNED":
                    order_list[found_index] = f"{search_code} - CANCELLED"
                    print(f"Cập nhật thành công: Đơn hàng {search_code} đã được hủy (CANCELLED).")
                elif current_status == "DELIVERING":
                    print("Đơn hàng đang được giao, không thể hủy.")
                elif current_status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể hủy.")
                elif current_status == "CANCELLED":
                    print("Đơn hàng đã được hủy trước đó.")
        
        case "5":
            print("\nThoát chương trình")
            break 
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")