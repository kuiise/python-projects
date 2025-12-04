percent = 300


if percent > 90 and percent < 100:
    print("You got an A!")
elif percent > 80 and percent < 90:
    print("You got a B!")
elif percent > 70 and percent < 80:
    print("You got a C!")
elif percent > 60 and percent < 70:
    print("You got a D!")
elif percent >= 0 and percent < 60:
    print("You got an F!")
else:
    print("This score is not possible")