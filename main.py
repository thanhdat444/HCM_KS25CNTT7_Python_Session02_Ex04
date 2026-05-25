age = int(input("Mời bạn nhập tuổi: "));
systolic_blood_pressure = int(input("Mời bạn nhập số đo huyết áp (mmHg): "));
blood_sugar = int(input("Mời bạn nhập số đường huyết (mg/dl): "));

# Trường hợp 1
if age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ");
elif age < 75 and (90 <= systolic_blood_pressure <= 140) and blood_sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT");
else:
    print("TỪ CHỐI PHẪU THUẬT");

# Trường hợp 2
if age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ");
else: 
    if age < 75 and ( 90 <= systolic_blood_pressure <= 140) and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT");
    else:
        print("TỪ CHỐI PHẪU THUẬT");

# Về độ ngắn gọn vì TH1
# về độ phức tạp vì TH2 sẽ khó hiểu hơn TH1;
