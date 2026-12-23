def calculate_total(minutes_list):
    total = sum(minutes_list)
    return total
total_minutes = calculate_total([20, 30, 40])  

def reached_target(target, total):
    if target > total:
        return "Target not reached."
    else:
        return "Target reached."
print(reached_target(200, total_minutes))

