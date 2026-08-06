# Exercise 06 - TV Channel Audience Survey (Flag-Controlled Loop)

channel = 0
people_count = 0

channel_4_houses = 0
channel_5_people = 0

channel = int(input("Enter the channel number (4 or 5, or 0 to stop): "))

while channel != 0:
    people_count = int(input("Enter the number of people watching: "))

    if channel == 4:
        channel_4_houses = channel_4_houses + 1
    elif channel == 5:
        channel_5_people = channel_5_people + people_count
    else:
        print("Invalid channel entered")

    channel = int(input("\nEnter the channel number (4 or 5, or 0 to stop): "))

print(f"\nNumber of houses watching channel 4: {channel_4_houses}")
print(f"Number of people watching channel 5: {channel_5_people}")