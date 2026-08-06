# Exercise 02 - Art Fair Works (Flag-Controlled Loop)

price = 0.0
artist_name = ""
category = ""

sculpture_count = 0
highest_sculpture_price = 0.0
highest_sculpture_artist = ""

work_count = 0
lowest_price = 0.0
lowest_category = ""

price = float(input("Enter the price of the work (or a value <= 0 to stop): "))

while price > 0:
    artist_name = input("Enter the artist name: ")
    category = input("Enter the category (Sculpture or Painting): ")

    work_count = work_count + 1

    if work_count == 1:
        lowest_price = price
        lowest_category = category
    elif price < lowest_price:
        lowest_price = price
        lowest_category = category
    else:
        lowest_price = lowest_price

    if category == "Sculpture" or category == "sculpture":
        sculpture_count = sculpture_count + 1
        if sculpture_count == 1:
            highest_sculpture_price = price
            highest_sculpture_artist = artist_name
        elif price > highest_sculpture_price:
            highest_sculpture_price = price
            highest_sculpture_artist = artist_name
        else:
            highest_sculpture_price = highest_sculpture_price

    price = float(input("\nEnter the price of the work (or a value <= 0 to stop): "))

if sculpture_count > 0:
    print(f"\nThe artist of the most expensive sculpture is {highest_sculpture_artist}")
else:
    print("\nNo sculptures were entered")

if work_count > 0:
    print(f"The category of the cheapest work is {lowest_category}")
else:
    print("No works were entered")