import app

# Test chuc nang muon thiet bi
def test_muon_thiet_bi():
    assert app.muon_thiet_bi("TB03", "SV004", 5) == True
    assert app.muon_thiet_bi("TB03", "SV005", 2) == False
    assert app.muon_thiet_bi("TB99", "SV006", 2) == False

    print("Kiem tra chuc nang muon thiet bi thanh cong!")


test_muon_thiet_bi()