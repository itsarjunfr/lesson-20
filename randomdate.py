#mktime-> returns seconds

#strftime-> string format time(time to string format)

#strptime->string parse time (formatted string to time )

#localtime->returns local time
import random
import time
def GetRandomDate(startdate, enddate):
    print('Printing random date between', startdate, 'and', enddate)
    randomgenerator = random.random()
    dateformat = '%m/%d/%Y'
    starttime = time.mktime(time.strptime(startdate, dateformat))
    endtime = time.mktime(time.strptime(enddate, dateformat))
    randomtime = starttime + randomgenerator * (endtime - starttime)
    randomdate = (time.strftime(dateformat, time.localtime(randomtime)))
    return randomdate
print('Random Date =', GetRandomDate('11/3/2009', '2/28/2026'))