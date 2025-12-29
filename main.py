print("Hello, Welcome to the grade checker!")

grade=int(input("Please enter your grade (0-100) " ))

if grade>=90:
    print("You got an A+")
    print("You passed")
elif grade>=80<90:
    print("You got an A! Amazing!")
    print("You passed")
elif grade>=70<75:
    print("You got a B, nice!")
    print("You passed") 
elif grade>=75<80:
    print("You got a B+")
    print("You passed") 
elif grade>=65<70:
    print("You got a C+")
    print("You passed") 
elif grade>=60<65:
    print("You got a C")
    print("You passed") 
elif grade>=55<60:
    print("You got a D")
    print("You failed")
elif grade<55:
    print("You got an F")
    print("You failed")