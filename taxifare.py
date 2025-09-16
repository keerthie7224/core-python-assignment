trips = [5, 10, 3] 
total_fare = 0

for i, d in enumerate(trips, start=1):
    fare = 50 + 10 * d
    print(f"Trip {i}: ${fare}")
    total_fare += fare

print(f"Total Fare: ${total_fare}")
