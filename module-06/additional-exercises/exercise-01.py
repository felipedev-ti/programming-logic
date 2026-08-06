# Exercise 01 - Traffic Speeding Fines

max_speed = float(input("Enter the maximum speed allowed: "))

plate = ""
is_ambulance = ""
speed = 0.0
fine = 0.0

car_count = 0
not_fined_count = 0
fined_count = 0
total_fines = 0.0
highest_fine = 0.0
highest_fine_plate = ""

speed = float(input("\nEnter the car speed (or 0 to stop): "))

while speed != 0:
    plate = input("Enter the car plate: ")
    is_ambulance = input("Is it an ambulance? (sim/não): ")

    car_count = car_count + 1

    if speed <= max_speed:
        print("Motorista está dentro da velocidade permitida!")
        not_fined_count = not_fined_count + 1
    elif is_ambulance == "sim":
        print("Motorista ultrapassou a velocidade máxima, mas é uma ambulância e não pagará multa")
        not_fined_count = not_fined_count + 1
    else:
        fine = (speed - max_speed) * 10.00
        print("Motorista ultrapassou a velocidade máxima")
        print(f"Valor da multa: {fine:.2f}")

        total_fines = total_fines + fine
        fined_count = fined_count + 1

        if fined_count == 1:
            highest_fine = fine
            highest_fine_plate = plate
        elif fine > highest_fine:
            highest_fine = fine
            highest_fine_plate = plate
        else:
            highest_fine = highest_fine

    speed = float(input("\nEnter the car speed (or 0 to stop): "))

not_fined_percentage = (not_fined_count / car_count) * 100

print(f"\nPercentage of drivers not fined: {not_fined_percentage:.2f}%")
print(f"Total amount collected in fines: {total_fines:.2f}")
print(f"Highest fine: {highest_fine:.2f} - Plate: {highest_fine_plate}")