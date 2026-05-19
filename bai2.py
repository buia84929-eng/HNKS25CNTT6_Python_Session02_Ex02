print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 or donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
  print("Result: NOT ELIGIBLE. Thank you for your interest.")

#(1) Phân tích lỗi
# Xác định toán tử logic đang bị sử dụng sai.
# khi nhập donor_age = 16 và donor_weight = 55 thì trả về true vì sử dụng toán tử or

# Dò luồng thực thi (trace code) với test case: donor_age = 16, donor_weight = 55.
# thực thi từ trên xuống dưới và kiểm tra if donor_age >= 18 (False) và donor_weight >= 50 (True)

# Giải thích sự khác biệt giữa toán tử and và or.
# and yêu cầu cả 2 điều kiện đều phải đúng, còn or chỉ cần 1 trong 2 điều kiện đúng 

#(2) Sửa lỗi
print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
  print("Result: NOT ELIGIBLE. Thank you for your interest.")