import app

# Kiểm tra chức năng mượn thiết bị
print("TEST 1:", app.muon_thiet_bi("TB01", "SV001", 3))
# Kết quả mong đợi: True

# Kiểm tra không cho mượn thiết bị đang được mượn
print("TEST 2:", app.muon_thiet_bi("TB01", "SV002", 2))
# Kết quả mong đợi: False

# Kiểm tra số lượng thiết bị đang được mượn
print("TEST 3:", app.xem_dang_muon())
# Kết quả mong đợi: 1

# Kiểm tra trả đúng hạn
print("TEST 4:", app.tra_thiet_bi("TB01", 3))
# Kết quả mong đợi: 0

# Kiểm tra trả quá hạn 2 ngày
app.muon_thiet_bi("TB02", "SV003", 3)
print("TEST 5:", app.tra_thiet_bi("TB02", 5))
# Kết quả mong đợi: 16000

# Kiểm tra mã thiết bị không tồn tại
print("TEST 6:", app.tra_thiet_bi("TB99", 2))
# Kết quả mong đợi: -1