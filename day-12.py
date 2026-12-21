fare = 500
passengers = int(input("How many passengers are there?"))
if passengers <= 0:
    print("Number of passengers must be above 0")
if passengers == 1:
    total = 500
    print(total)
if passengers > 1:
    total = fare * passengers
    print(total)
