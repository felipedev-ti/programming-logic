# Exercise 04 - Car Overtaking Simulation

car1_position = 14
car2_position = 200

car1_speed = 120
car2_speed = 80

hours = 0

while car1_position <= car2_position:
    hours = hours + 1
    car1_position = car1_position + car1_speed
    car2_position = car2_position + car2_speed

print(f"\nThe first car will overtake the second car after {hours} hours")