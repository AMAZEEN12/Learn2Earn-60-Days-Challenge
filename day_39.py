def positive_numbers(numbers):
    list_of_numbers = []
    for num in numbers:
        if isinstance(num, int) and num > 0:
            list_of_numbers.append(num)
    print(len(list_of_numbers))
positive_numbers([4, -2, 0, 7])
positive_numbers([])
positive_numbers([-1, -5])

#Hints I got;
#Think about how the loop worked on the list of names.
#The loop variable holds one item at a time.
#Start counting from 0 and add 1 only for positive values.
#Return the result after the loop has finished.