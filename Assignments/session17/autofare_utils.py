from math import ceil

def calculate_fare(distance_km, waiting_minutes=0):
    total_fare = 0
    if distance_km < 1.5:
        total_fare = 25
    else:
        total_fare = 25 + ((distance_km - 1.5)*13) + waiting_minutes

    return ceil(total_fare)

def night_fare(distance_km, start_hour):
    fare = calculate_fare(distance_km)
    if start_hour < 5 or start_hour >= 22:
        return ceil(fare * 1.25)
    return fare    
