
import sys

def check_eligibility(age, weight):

    if age >= 18 and age <= 65 and weight >= 50:
        return "Eligible for Blood Donation"
    else:
        return "Not Eligible for Blood Donation"


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python blood_donation.py age weight")
        sys.exit(1)

    age = int(sys.argv[1])
    weight = float(sys.argv[2])

    result = check_eligibility(age, weight)

    print("Blood Donation Eligibility")
    print("Age:", age, "years")
    print("Weight:", weight, "kg")
    print("Eligibility Status:", result)
