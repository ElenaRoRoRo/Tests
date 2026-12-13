salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

months = 10
total_spend = 0
for i in range(months):
    total_spend += salary - spend
    spend *= 1+increase

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", f"{-total_spend:.0f}")
