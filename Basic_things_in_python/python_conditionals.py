x = 10

if x > 5:
    print("x is greater than 5")

# if-else structure
if x % 2 == 0:
    print("x is even")
else:
    print("x is odd")

# if-elif-else structure
grade = 85

if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
elif grade >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# Using logical operators
is_sunny = True
is_warm = False

if is_sunny and is_warm:
    print("Let's go outside!")
elif is_sunny and not is_warm:
    print("Wear a jacket!")
else:
    print("Maybe stay inside.")

# Nested conditionals
age = 25
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Access granted.")
    else:
        print("You need a ticket.")
else:
    print("Access denied due to age.")
