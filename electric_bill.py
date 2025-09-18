#import datetime
 
 
 
#date_now = datetime.datetime(2025, 9, 18)
#date_then = datetime.datetime(2025, 8, 10)
 
#date_diff = (date_now - date_then).days
#print(date_diff)
 
#number = input()




#-------------------------------------------




import datetime

start_year = input("Vilket år:")
start_month = input("Vilket månth:")
start_day = input("Vilket day start day: ")

end_year = input("Skriv in slut året: ")
end_month = input("Skriv in slut månad: ")
end_day = input("Skriv in slut dag: ")

start_year = int(start_year)
start_month = int(start_month)
start_day = int(start_day)
end_year = int(end_year)
end_month = int(end_month)
end_day = int(end_day)

start_elmäter = input("Elmätarens start värde:")
end_elmäter = input("Elmätarens slutvärde")

dags_avgiften = input("skriv in dagsavgiften:")
kwh_price = input("skriv in kw/h pris:")


Start_time = datetime.datetime(start_year, start_month, start_day)

end_time = datetime.datetime(end_year, end_month, end_day)

start_elmäter = int(start_elmäter)
end_elmäter = int(end_elmäter)

total_days = (end_time - Start_time).days

Total_usage = (end_elmäter - start_elmäter)

print("Total kw/h", Total_usage) 

kwh_price = int(kwh_price)

dags_avgiften = int(dags_avgiften)

total_price = Total_usage * kwh_price + total_days * dags_avgiften
total_price *= 1.25

print("Det kommer kosta", total_price, "KRONOR!")