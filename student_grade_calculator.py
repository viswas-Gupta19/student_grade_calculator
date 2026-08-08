# Python Student Grade Calculator

marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks")

elif marks >= 90:
    print("A+ Grade\nExcellent")

elif marks >= 80:
    print("A Grade\nGood Job")

elif marks >= 70:
    print("B Grade")

elif marks >= 60:
    print("C Grade")

elif marks >= 50:
    print("D Grade")

else:
    print("Fail\nNeeds more practice")
