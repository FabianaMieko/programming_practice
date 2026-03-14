Principle = 0
Rate = 0
Time = 0

while Principle <= 0:
    Principle = float(input("Enter the principle amount: "))
    if Principle <= 0:
        print("Principle can't be less than or equal to zero.")

while Rate <= 0:
    Rate = float(input("Enter the interest rate: "))
    if Rate <= 0:
        print("Interest rate can't be less than or equal to zero.")

while Time <= 0:
    Time = int(input("Enter the time in years: "))
    if Time <= 0:
        print("Time can't be less than or equal to zero.")

Total = Principle * pow((1 + Rate / 100), Time)
print(f"Balance after {Time} year/s: ${Total:.2f}")