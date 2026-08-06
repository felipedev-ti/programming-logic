# Exercise 04 - Infant Mortality Rate (Flag-Controlled Loop)

born_children = int(input("Enter the number of children born in the period: "))

sex = ""
months_of_life = 0

dead_count = 0
under_one_year_count = 0
male_one_year_or_more_count = 0

sex = input("\nEnter the sex of the dead child ('feminino' or 'masculino', or an invalid value to stop): ")

while sex == "feminino" or sex == "masculino":
    months_of_life = int(input("Enter the number of months the child lived: "))

    dead_count = dead_count + 1

    if months_of_life < 12:
        under_one_year_count = under_one_year_count + 1
    else:
        under_one_year_count = under_one_year_count

    if sex == "masculino" and months_of_life >= 12:
        male_one_year_or_more_count = male_one_year_or_more_count + 1
    else:
        male_one_year_or_more_count = male_one_year_or_more_count

    sex = input("\nEnter the sex of the dead child ('feminino' or 'masculino', or an invalid value to stop): ")

mortality_percentage = (dead_count / born_children) * 100

print(f"\nPercentage of dead children in the period: {mortality_percentage}%")
print(f"Number of children who did not complete one year of life: {under_one_year_count}")
print(f"Number of male children who died with one year of life or more: {male_one_year_or_more_count}")