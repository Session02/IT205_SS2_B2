print ("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age : "))
donor_weight = float(input("Enter donor's weight (kg) : "))

# HỆ THỐNG KIỂM TRA ĐIỀU KIỆN HIẾN MÁU
if donor_age >= 18 and donor_weight >= 50:
    print ("Result: ELIGIBLE. Please proceed to the blood donation room")
else:   
    if donor_age < 18 and donor_weight < 50:
        print ("Vừa thiếu cân vừa không đủ tuổi")
    elif donor_age < 18:
        print ("Không đủ tuổi")
    else:
        print ("Thiếu cân")
    print ("Result: NOT ELIGIBLE. Thank you for your interest.")

# TOÁN TỬ OR TRONG ĐỀ BÀI ĐANG BỊ SỬ DỤNG SAI LOGIC VÌ NẾU MỘT TRONG HAI ĐIỀU KIỆN ĐÚNG THÌ CODE
# VẪN SẼ CHẠY, DẪN ĐẾN VIỆC SAI LOGIC BÀI TOÁN, THAY VÀO ĐÓ NÊN DÙNG TOÁN TỬ AND VÌ SẼ PHẢI ĐÚNG CẢ HAI
# ĐIỀU KIỆN THÌ CODE MỚI CHẠY