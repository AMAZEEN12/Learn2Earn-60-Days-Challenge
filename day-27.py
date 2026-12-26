def number_of_passengers():
    passengers = int(input("How many passengers are there?\n"))
    return passengers
total_passengers = number_of_passengers()

def calculate_total(fare, count):
    fare_total = fare * count
    return fare_total
total_price = calculate_total(250, total_passengers)

def report():
    print(f'The total cost of transportation is {total_price}')
report()