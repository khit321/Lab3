import Lab2.bmi as ABC

def test_CalcBMI_underweight():
    expected = -1
    result = ABC.calculate_bmi(1.71, 37)
    assert(result == expected)


def test_CalcBMI_overweight():
    expected = 1
    result = ABC.calculate_bmi(1.71, 97)
    assert(result == expected)


def test_CalcBMI_normalweight():
    expected = 0
    result = ABC.calculate_bmi(1.71, 57)
    assert(result == expected)