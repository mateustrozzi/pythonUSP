segundos = int(input("Por favor, entre com o número de segundos que deseja converter:"))
minutos = segundos // 60
segundos = segundos % 60
horas = minutos // 60
minutos = minutos % 60
dias = horas // 24
horas = horas % 24
print(dias,"dias,", horas,"horas,", minutos,"minutos e" ,segundos, "segundos.")
