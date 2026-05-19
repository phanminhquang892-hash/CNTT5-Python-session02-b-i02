""" 
Hệ thống bị lỗi vì dùng toán tử or thay vì and.

or chỉ cần đúng 1 điều kiện là được duyệt, nên:

16 tuổi nhưng nặng 55kg vẫn được chấp nhận.
22 tuổi nhưng nặng 45kg cũng được chấp nhận.

Trong khi hiến máu phải đủ cả:

Tuổi ≥ 18
Cân nặng ≥ 50kg
"""

print("--- BLOOD DONOR SCREENING SYSTEM --")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight(kg):"))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")