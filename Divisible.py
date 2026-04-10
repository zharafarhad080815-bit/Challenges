numerator = int(input("Enter the numerator: "))
denominator = int(input("Enter the denominator: "))
if numerator % denominator == 0:
    print(numerator, "is divisible by", denominator, "and the result is", numerator // denominator)
else:
    print(numerator, "is not divisible by", denominator)    
