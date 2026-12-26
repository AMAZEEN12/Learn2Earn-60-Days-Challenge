list_numbers = [-20, 30, 50]
list_numbers1 = []
list_numbers2 = [90, 50, 40]
list_numbers3 = [90, -50, 40]
list_numbers4 = [90, 50, 0]
list_numbers5 = [-90, 50, 40]

def calculate_total(numbers):
    total = 0
    for num in numbers:
        if num < 0:
            #print("Number can't contain negatives")
            continue
        else:
            total += num
    return total

print(calculate_total(list_numbers)) #Expected: 80      Actual: 80
print(calculate_total(list_numbers1)) #Expected: 0      Actual: 0
print(calculate_total(list_numbers2)) #Expected: 180    Actual: 180
print(calculate_total(list_numbers3)) #Expected: 130    Actual: 130
print(calculate_total(list_numbers4)) #Expected: 140    Actual: 140
print(calculate_total(list_numbers5)) #Expected: 90     Actual: 90
