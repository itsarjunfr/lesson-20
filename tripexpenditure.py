def hotel_cost(nights):
    return 200*nights
def plane_ride_cost(country):
    if country=='USA':
        return 800
    elif country=='France':
        return 600
    elif country=='Australia':
        return 200
def rental_car_cost(days):
    if days>7:
        return days*50
    else:
        return days*30
def trip_cost(city, days, spending_money):
    return rental_car_cost(days) + hotel_cost(days) + plane_ride_cost(city) + spending_money
days = int(input('Length of stay: '))
city = input('Location of vaction: ')
spending_money = int(input('Enter allowance for the trip: '))
print('Cost of hotel room:', hotel_cost(days))
print('Cost of car rental:', rental_car_cost(days))
print('Cost of flight:', plane_ride_cost(city))
print('Allowance for trip:', spending_money)
print('Total cost of trip:', trip_cost(city, days, spending_money))