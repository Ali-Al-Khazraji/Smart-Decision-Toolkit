"""
Core decision-making logic
"""

def classify_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"


def is_even(number):
    return number % 2 == 0


def calculate_discount(price):
    if price >= 100:
        return price * 0.10
    return 0


def grade_evaluation(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    return "F"


def eligibility_check(age):
    return age >= 18