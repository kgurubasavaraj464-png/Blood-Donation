
from blood_donation import check_eligibility

def test_eligible_donor():
    assert check_eligibility(25, 60) == "Eligible for Blood Donation"

def test_minimum_age():
    assert check_eligibility(18, 50) == "Eligible for Blood Donation"

def test_maximum_age():
    assert check_eligibility(65, 55) == "Eligible for Blood Donation"

def test_age_below_18():
    assert check_eligibility(17, 60) == "Not Eligible for Blood Donation"

def test_age_above_65():
    assert check_eligibility(66, 60) == "Not Eligible for Blood Donation"

def test_weight_below_50():
    assert check_eligibility(25, 45) == "Not Eligible for Blood Donation"

def test_both_conditions_fail():
    assert check_eligibility(17, 45) == "Not Eligible for Blood Donation"

def test_weight_exactly_50():
    assert check_eligibility(30, 50) == "Eligible for Blood Donation"
