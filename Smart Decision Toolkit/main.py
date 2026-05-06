"""
Smart Decision Toolkit
Author: Ali Al-Khazraji
"""

from decision_engine import *
from validators import *

def main():
    while True:
        print("\n=== Smart Decision Toolkit ===")
        print("1. Classify number")
        print("2. Check even/odd")
        print("3. Calculate discount")
        print("4. Evaluate grade")
        print("5. Check eligibility (18+)")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            num = get_int("Enter a number: ")
            print(f"Result: {classify_number(num)}")

        elif choice == "2":
            num = get_int("Enter a number: ")
            print("Even" if is_even(num) else "Odd")

        elif choice == "3":
            price = get_float("Enter price: ")
            discount = calculate_discount(price)
            print(f"Discount: ${discount:.2f}")
            print(f"Final price: ${price - discount:.2f}")

        elif choice == "4":
            mark = get_int("Enter mark: ")
            print(f"Grade: {grade_evaluation(mark)}")

        elif choice == "5":
            age = get_int("Enter age: ")
            print("Eligible" if eligibility_check(age) else "Not eligible")

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()