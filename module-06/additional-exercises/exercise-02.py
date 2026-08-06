# Exercise 02 - Farm Hotels Survey

hotel_name = ""
distance = 0.0
avg_visitors = 0.0
access_type = 0

far_hotels_count = 0

unpaved_count = 0
unpaved_visitors_sum = 0.0

hotel_count = 0
farthest_distance = 0.0
farthest_hotel_name = ""

hotel_name = input("Enter the hotel name (or 'sair' to stop): ")

while hotel_name != "sair":
    distance = float(input("Enter the distance from the city center (km): "))
    avg_visitors = float(input("Enter the average number of visitors on the last holiday: "))
    access_type = int(input("Enter the access type (0 - unpaved, 1 - paved): "))

    hotel_count = hotel_count + 1

    if distance > 15:
        far_hotels_count = far_hotels_count + 1
    else:
        far_hotels_count = far_hotels_count

    if access_type == 0:
        unpaved_count = unpaved_count + 1
        unpaved_visitors_sum = unpaved_visitors_sum + avg_visitors
    elif access_type == 1 and avg_visitors < 1000:
        print(f"Hotel {hotel_name} - Distance: {distance} km")
    else:
        unpaved_count = unpaved_count

    if hotel_count == 1:
        farthest_distance = distance
        farthest_hotel_name = hotel_name
    elif distance > farthest_distance:
        farthest_distance = distance
        farthest_hotel_name = hotel_name
    else:
        farthest_distance = farthest_distance

    hotel_name = input("\nEnter the hotel name (or 'sair' to stop): ")

print(f"\nNumber of hotels more than 15km from the center: {far_hotels_count}")

if unpaved_count > 0:
    unpaved_average = unpaved_visitors_sum / unpaved_count
    print(f"Average visitors on unpaved-access hotels: {unpaved_average:.2f}")
else:
    print("No unpaved-access hotels were entered")

print(f"The farthest hotel from the center is {farthest_hotel_name}")