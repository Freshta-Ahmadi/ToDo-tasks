# weaks-----1 day remain sometimes 2 days
# year------days of 366

# year
# season=4 seasons
# month=12 months
# weak= 52 weaks
# days= 365 days
# hours= 8760 hours 
# minute= 525600 minutes
# second= 31536000 seconds
# ml second= 3153600000 ms


current_age=input("inter your age: ")
die_age=input("inter the age you want to die: ")

age=int(die_age)-int(current_age)
year=f"you have {age} years to live."
season=f"you have {age*4} seasons to live."
month=f"you have {age*12} months to live."
weak=f"you have {age*52} weaks to live."
day=f"you have {age*365} days to live."
hour=f"you have {age*8760} hours to live."
minute=f"you have {age*525600} minutes to live."
second=f"you have {age*31536000} seconds to live."
ms=f"you have {age*3153600000} ms to live."
print(age)
print(year)
print(season)
print(month)
print(weak)
print(day)
print(hour)
print(minute)
print(second)
print(ms)