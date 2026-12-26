number = int(5)
print(number)
#Writing int('five') triggers a ValueError because five is a text and not a number.
#Writing int(5) changes the error

list_of_fruits = ["Apple", "Orange", "Banana", "Mango"]
print(list_of_fruits[2])
#Printing an index of 9 gives an IndexError because the list doesn't have any item on index 9
#Printing indexes that exist in the list erases the error


age = f'Age: {25}'
print(age)
#TypeError occurs because the action can't be completed as String cannot just be added to int - "Age " + 25
#It can be corrected if we write it with an f-string
