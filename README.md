# student_grade_calculator
A beginner-friendly Python program that assigns grades based on marks from 0 to 100. It demonstrates if-elif-else statements, logical operators, input validation, and conditional decision-making in Python.
# Python Student Grade Calculator

## 📌 Overview

The **Python Student Grade Calculator** is a simple beginner-friendly program that takes a student's marks as input and assigns a grade based on the marks obtained.

It also validates whether the entered marks are within the valid range of 0 to 100.

## ✨ Features

- Accepts marks from the user
- Validates marks between 0 and 100
- Assigns grades based on marks
- Displays a performance message
- Uses conditional decision-making

## 📊 Grading System

| Marks | Grade |
|-------|-------|
| 90–100 | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| Below 50 | Fail |

## 🛠️ Concepts Practiced

- `input()`
- `int()`
- Variables
- `if`
- `elif`
- `else`
- Logical operator `or`
- Conditional statements
- Input validation

## 💻 Source Code

```python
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
```

## ▶️ Example

### Input

```text
Enter your marks: 92
```

### Output

```text
A+ Grade
Excellent
```

### Another Example

```text
Enter your marks: 45
```

Output:

```text
Fail
Needs more practice
```

## 📂 Project Structure

```text
Python-Student-Grade-Calculator/
│
├── student_grade_calculator.py
└── README.md
```

## 🎯 Learning Objective

This project helps beginners understand how Python makes decisions using `if`, `elif`, and `else` statements while also practicing logical operators and input validation.

---

⭐ Part of my Python learning journey and beginner programming practice.
