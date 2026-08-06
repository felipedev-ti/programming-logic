# Exercise 07 - Population Growth Projection

current_year = int(input("Enter the current year: "))
population = float(input("Enter today's population: "))

year = current_year

while year <= 2050:
    print(f"{year} - {population:.2f}")
    population = population + (population * 0.10)
    year = year + 1