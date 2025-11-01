from main import classify_number
def test_positive_even():
    assert classify_number(2) == "Positive Even"
def test_positive_odd():
    assert classify_number(3) == "Positive Odd"
def test_negative():
    assert classify_number(-1) == "Negative"
def test_zero():
    assert  classify_number(0) == "Zero"

    # cong thuc tinh do bao phu ma

    # ( so dong duoc thuc thi / tong so dong ) * 100
    # la ra duoc phan tram do bao phu