fruits = ["Mango", "banana", "Cherries", "Banana", "banana"]
lower_fruits = set(fruit.lower() for fruit in fruits)
print(len(lower_fruits))

names = ["Ada", "chidi", "ADA", "Ngozi", " Chidi", "", "ngozi", "Emeka"]
def count_unique(names):
    cleaned_names = [name.strip() for name in names if name.strip()]
    lower_case = set(name.lower() for name in cleaned_names)
    return (len(lower_case))

print(count_unique(names))

#For line 7, name.strip() works to first of all remove every extra space typed before and after each name 
# and if name.strip() is used to skip empty name, if not, empty spaces are counted as names too.
# Then on line 8, I used the lower() to put all names in lowercase so Ada and ADA are seen as same name.