parking_lot = []
next_id = 1

while True:
    print("\n" + "="*45)
    print(f"{'QUAN LY BAI XE - SMART PARKING':^45}")
    print("="*45)
    print(" 1. Check-in (Dang ky xe vao)")
    print(" 2. Bao cao ton kho (Hien thi danh sach)")
    print(" 3. Tim kiem xe (Theo bien so)")
    print(" 4. Check-out (Xu ly xe ra & Tinh phi)")
    print(" 5. Thoat chuong trinh")
    print("="*45)
    
    choice = input("Nhap lua chon cua ban (1-5): ").strip()
    
    if choice not in ["1", "2", "3", "4", "5"]:
        print("[Loi - ERR-01]: Lua chon khong hop le, vui long nhap lai tu 1 den 5!")
        continue
        
    if choice == "1":
        plate = input("Nhap bien so xe: ").strip().upper()
        if not plate:
            print("[Loi - ERR-03]: Bien so xe khong duoc de trong!")
            continue
            
        is_duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                is_duplicate = True
                break
        if is_duplicate:
            print(f"[Loi - ERR-02]: Bien so {plate} da ton tai trong bai xe!")
            continue
            
        while True:
            type_input = input("Nhap loai xe (1: Xe may, 2: O to): ").strip()
            if type_input in ["1", "2"]:
                vehicle_type = int(type_input)
                break
            print("[Loi - ERR-03]: Loai xe phai la 1 (Xe may) hoac 2 (O to)!")
            
        while True:
            try:
                entry_time = int(input("Nhap gio vao (0-23): "))
                if 0 <= entry_time <= 23:
                    break
                print("[Loi - ERR-03]: Gio vao phai nam trong khoang tu 0 den 23!")
            except ValueError:
                print("[Loi - ERR-03]: Gio vao phai la mot so nguyen!")
                
        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }
        parking_lot.append(new_vehicle)
        print(f"[Thanh cong]: Dang ky xe ID {next_id} vao bai thanh cong!")
        next_id += 1
        
    elif choice == "2":
        if not parking_lot:
            print("[Thong bao: Bai xe hien dang trong!]")
            continue
            
        print("\n" + "-"*45)
        header = f"{'ID':<5} | {'Bien so xe':<15} | {'Loai xe':<10} | {'Gio vao':<7}"
        print(header)
        print("-" * len(header))
        
        for vehicle in parking_lot:
            type_str = "Xe may" if vehicle["type"] == 1 else "O to"
            print(f"{vehicle['id']:<5} | {vehicle['plate']:<15} | {type_str:<10} | {vehicle['entry_time']:<7}")
        print("-"*45)
        
    elif choice == "3":
        search_plate = input("Nhap bien so xe can tim: ").strip().upper()
        if not search_plate:
            print("[Loi - ERR-03]: Du lieu tim kiem khong duoc de trong!")
            continue
            
        target_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == search_plate:
                target_vehicle = vehicle
                break
                
        if target_vehicle:
            print(f"Thong tin chi tiet: {{'id': {target_vehicle['id']}, 'plate': '{target_vehicle['plate']}', 'type': {target_vehicle['type']}, 'entry_time': {target_vehicle['entry_time']}}}")
        else:
            print(f"[Loi]: Khong tim thay bien so {search_plate} trong he thong!")
            
    elif choice == "4":
        checkout_plate = input("Nhap bien so xe can ra: ").strip().upper()
        if not checkout_plate:
            print("[Loi - ERR-03]: Bien so xe khong duoc de trong!")
            continue
            
        target_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == checkout_plate:
                target_vehicle = vehicle
                break
                
        if not target_vehicle:
            print(f"[Loi]: Khong tim thay bien so {checkout_plate} trong he thong!")
            continue
            
        while True:
            try:
                exit_time = int(input("Nhap gio ra (0-23): "))
                if not (0 <= exit_time <= 23):
                    print("[Loi - ERR-03]: Gio ra phai nam trong khoang tu 0 den 23!")
                    continue
                if exit_time < target_vehicle["entry_time"]:
                    print("[Loi]: Gio ra phai sau hoac bang gio vao!")
                    continue
                break
            except ValueError:
                print("[Loi - ERR-03]: Gio ra phai la mot so nguyen!")
                
        hourly_rate = 5000 if target_vehicle["type"] == 1 else 30000
        duration = exit_time - target_vehicle["entry_time"]
        total_fee = duration * hourly_rate
        
        print(f"Tong phi phai tra: {total_fee} VND")
        parking_lot.remove(target_vehicle)
        print(f"[Thanh cong]: Da xoa xe ID {target_vehicle['id']} thanh cong!")
        
    elif choice == "5":
        print("\nChuong trinh ket thuc. Tam biet!")
        break