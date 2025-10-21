number_of_ages = int(input("Enter number of ages: "))

total_age = 0

for age in range(number_of_ages):
    age = int(input("Enter age:"))
    total_age +=  age

print(total_age)