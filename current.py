from datetime import date, time, datetime
today = date.today()
now = datetime.now()
print('The date today is: ', today)
print('The time right now is: ', now)
print('Date components: ', today.year, today.month, today.day)