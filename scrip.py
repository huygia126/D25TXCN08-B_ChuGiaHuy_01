players = [
    {
        "ma_ct": "CT01",
        "ten": "Nguyen Van A",
        "so_tran": 10,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    },
    {
        "ma_ct": "CT02",
        "ten": "Tran Van B",
        "so_tran": 12,
        "ban_thang": 22,
        "kien_tao": 8,
        "diem_thanh_tich": 52,
        "danh_hieu": "Vàng"
    }
]

while True:
    print("\n================ MENU QUẢN LÝ CẦU THỦ ================")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê số lượng theo danh hiệu")
    print("8. Hiển thị cầu thủ có danh hiệu cao nhất / thấp nhất")
    print("0. Thoát")
    print("======================================================")
    
    choice = input("Nhập lựa chọn của bạn (0-8): ").strip()
    
    if choice == '1':
        if len(players) == 0:
            print("\n=== DANH SÁCH TRỐNG ===")
        else:
            print("\n" + "="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
            print("-"*85)
            for p in players:
                print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85 + "\n")
            
    elif choice == '2':
        print("\n--- THÊM MỚI CẦU THỦ ---")
        
        while True:
            ma_ct = input("Nhập Mã CT: ").strip().upper()
            if ma_ct == "":
                print("Mã cầu thủ không được để trống!")
                continue
                
            trung_ma = False
            for p in players:
                if p['ma_ct'] == ma_ct:
                    trung_ma = True
                    break
            
            if trung_ma == True:
                print("Mã cầu thủ đã tồn tại! Vui lòng nhập mã khác.")
            else:
                break
                
        ten = input("Nhập Tên cầu thủ: ").strip()
        
        while True:
            so_tran_str = input("Nhập Số trận: ").strip()
            la_so = True
            if so_tran_str == "":
                la_so = False
            for chu_cai in so_tran_str:
                if chu_cai < '0' or chu_cai > '9':
                    la_so = False
                    break
                    
            if la_so:
                so_tran = int(so_tran_str)
                break
            else:
                print("Số trận phải là số nguyên >= 0!")

        while True:
            ban_thang_str = input("Nhập Số bàn thắng: ").strip()
            la_so = True
            if ban_thang_str == "":
                la_so = False
            for chu_cai in ban_thang_str:
                if chu_cai < '0' or chu_cai > '9':
                    la_so = False
                    break
                    
            if la_so:
                ban_thang = int(ban_thang_str)
                break
            else:
                print("Số bàn thắng phải là số nguyên >= 0!")

        while True:
            kien_tao_str = input("Nhập Số kiến tạo: ").strip()
            la_so = True
            if kien_tao_str == "":
                la_so = False
            for chu_cai in kien_tao_str:
                if chu_cai < '0' or chu_cai > '9':
                    la_so = False
                    break
                    
            if la_so:
                kien_tao = int(kien_tao_str)
                break
            else:
                print("Số kiến tạo phải là số nguyên >= 0!")

        diem = (ban_thang * 2) + kien_tao
        if diem > 40:
            danh_hieu = "Vàng"
        elif diem > 20:
            danh_hieu = "Bạc"
        else:
            danh_hieu = "Đồng"

        new_player = {
            "ma_ct": ma_ct,
            "ten": ten,
            "so_tran": so_tran,
            "ban_thang": ban_thang,
            "kien_tao": kien_tao,
            "diem_thanh_tich": diem,
            "danh_hieu": danh_hieu
        }
        players.append(new_player)
        print(f"Thêm thành công cầu thủ {ten}!")

    elif choice == '3':
        print("\n--- CẬP NHẬT CHỈ SỐ ---")
        ma_ct = input("Nhập Mã CT cần cập nhật: ").strip().upper()
        
        vi_tri = -1
        for i in range(len(players)):
            if players[i]['ma_ct'] == ma_ct:
                vi_tri = i
                break
                
        if vi_tri == -1:
            print("Không tìm thấy cầu thủ có mã này!")
        else:
            print(f"Đang cập nhật cho cầu thủ: {players[vi_tri]['ten']}")
            
            while True:
                ban_thang_str = input(f"Nhập Số bàn thắng mới (Hiện tại: {players[vi_tri]['ban_thang']}): ").strip()
                la_so = True
                if ban_thang_str == "": la_so = False
                for c in ban_thang_str:
                    if c < '0' or c > '9': la_so = False
                if la_so:
                    ban_thang = int(ban_thang_str)
                    break
                else:
                    print("Số bàn thắng phải là số nguyên >= 0!")

            while True:
                kien_tao_str = input(f"Nhập Số kiến tạo mới (Hiện tại: {players[vi_tri]['kien_tao']}): ").strip()
                la_so = True
                if kien_tao_str == "": la_so = False
                for c in kien_tao_str:
                    if c < '0' or c > '9': la_so = False
                if la_so:
                    kien_tao = int(kien_tao_str)
                    break
                else:
                    print("Số kiến tạo phải là số nguyên >= 0!")

            diem = (ban_thang * 2) + kien_tao
            if diem > 40:
                danh_hieu = "Vàng"
            elif diem > 20:
                danh_hieu = "Bạc"
            else:
                danh_hieu = "Đồng"
                
            players[vi_tri]['ban_thang'] = ban_thang
            players[vi_tri]['kien_tao'] = kien_tao
            players[vi_tri]['diem_thanh_tich'] = diem
            players[vi_tri]['danh_hieu'] = danh_hieu
            print("Cập nhật thông tin thành công!")

    elif choice == '4':
        print("\n--- XÓA CẦU THỦ ---")
        ma_ct = input("Nhập Mã CT cần xóa: ").strip().upper()
        
        vi_tri = -1
        for i in range(len(players)):
            if players[i]['ma_ct'] == ma_ct:
                vi_tri = i
                break
                
        if vi_tri == -1:
            print("Không tìm thấy cầu thủ có mã này!")
        else:
            xac_nhan = input(f"Bạn có chắc muốn xóa cầu thủ {players[vi_tri]['ten']}? (Y/N): ").strip().upper()
            if xac_nhan == 'Y':
                players.pop(vi_tri)
                print("Xóa cầu thủ thành công!")
            else:
                print("Đã hủy thao tác xóa.")

    elif choice == '5':
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        keyword = input("Nhập Mã CT hoặc Tên cầu thủ cần tìm: ").strip().lower()
        
        ket_qua = []
        for p in players:
            if (keyword in p['ten'].lower()) or (keyword == p['ma_ct'].lower()):
                ket_qua.append(p)
                
        if len(ket_qua) == 0:
            print("Không tìm thấy cầu thủ nào!")
        else:
            print(f"\nTìm thấy {len(ket_qua)} kết quả:")
            print("\n" + "="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
            print("-"*85)
            for p in ket_qua:
                print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85 + "\n")

    elif choice == '6':
        if len(players) == 0:
            print("Danh sách trống, không thể sắp xếp.")
        else:
            print("\n--- SẮP XẾP DANH SÁCH ---")
            print("1. Sắp xếp theo Điểm thành tích giảm dần")
            print("2. Sắp xếp theo Bàn thắng giảm dần")
            sub_choice = input("Chọn kiểu sắp xếp (1 hoặc 2): ").strip()
            
            list_sap_xep = []
            for p in players:
                list_sap_xep.append(p)
                
            n = len(list_sap_xep)
            
            if sub_choice == '1':
                for i in range(n - 1):
                    for j in range(i + 1, n):
                        if list_sap_xep[i]['diem_thanh_tich'] < list_sap_xep[j]['diem_thanh_tich']:
                            tam = list_sap_xep[i]
                            list_sap_xep[i] = list_sap_xep[j]
                            list_sap_xep[j] = tam
                
                print("\n[DANH SÁCH SAU KHI SẮP XẾP THEO ĐIỂM GIẢM DẦN]")
                print("\n" + "="*85)
                print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
                print("-"*85)
                for p in list_sap_xep:
                    print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
                print("="*85 + "\n")
                
            elif sub_choice == '2':
                for i in range(n - 1):
                    for j in range(i + 1, n):
                        if list_sap_xep[i]['ban_thang'] < list_sap_xep[j]['ban_thang']:
                            tam = list_sap_xep[i]
                            list_sap_xep[i] = list_sap_xep[j]
                            list_sap_xep[j] = tam
                            
                print("\n[DANH SÁCH SAU KHI SẮP XẾP THEO BÀN THẮNG GIẢM DẦN]")
                print("\n" + "="*85)
                print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
                print("-"*85)
                for p in list_sap_xep:
                    print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
                print("="*85 + "\n")
            else:
                print("Lựa chọn không hợp lệ!")

    elif choice == '7':
        print("\n--- THỐNG KÊ SỐ LƯỢNG THEO DANH HIỆU ---")
        vang = 0
        bac = 0
        dong = 0
        for p in players:
            if p['danh_hieu'] == "Vàng":
                vang += 1
            elif p['danh_hieu'] == "Bạc":
                bac += 1
            elif p['danh_hieu'] == "Đồng":
                dong += 1
        print(f"* Danh hiệu Vàng: {vang} cầu thủ")
        print(f"* Danh hiệu Bạc : {bac} cầu thủ")
        print(f"* Danh hiệu Đồng: {dong} cầu thủ")

    elif choice == '8':
        if len(players) == 0:
            print("Danh sách trống!")
        else:
            print("\n--- CẦU THỦ CÓ DANH HIỆU CAO NHẤT VÀ THẤP NHẤT ---")
            max_weight = -1
            min_weight = 4
            
            for p in players:
                if p['danh_hieu'] == "Vàng":
                    weight = 3
                elif p['danh_hieu'] == "Bạc":
                    weight = 2
                else:
                    weight = 1
                    
                if weight > max_weight:
                    max_weight = weight
                if weight < min_weight:
                    min_weight = weight

            danh_sach_cao_nhat = []
            danh_sach_thap_nhat = []
            for p in players:
                if p['danh_hieu'] == "Vàng":
                    w = 3
                elif p['danh_hieu'] == "Bạc":
                    w = 2
                else:
                    w = 1
                    
                if w == max_weight:
                    danh_sach_cao_nhat.append(p)
                if w == min_weight:
                    danh_sach_thap_nhat.append(p)

            print(f"\n=> Nhóm cầu thủ có danh hiệu CAO NHẤT hiện tại:")
            print("\n" + "="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
            print("-"*85)
            for p in danh_sach_cao_nhat:
                print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85 + "\n")
            
            print(f"=> Nhóm cầu thủ có danh hiệu THẤP NHẤT hiện tại:")
            print("\n" + "="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<25}{'Số trận':<10}{'Bàn thắng':<12}{'Kiến tạo':<10}{'Điểm TT':<10}{'Danh hiệu':<10}")
            print("-"*85)
            for p in danh_sach_thap_nhat:
                print(f"{p['ma_ct']:<10}{p['ten']:<25}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85 + "\n")

    elif choice == '0':
        print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 0 đến 8!")