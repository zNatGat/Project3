import random

# === SIMULATEUR DE TRADES ===

capital = 1000
nb_trades = 100
gains = 0
pertes = 0

for i in range(nb_trades):
    resultat = random.uniform(-5, 5)
    capital = capital * (1 + resultat / 100)
    if resultat <= 0:
        pertes += 1
    else:
        gains += 1

print("--------------------------------------------")
print(f"Capital final après {nb_trades} trades : {capital:.2f} €")
print(f"Trades gagnants : {gains}")
print(f"Trades perdants : {pertes}")
print("--------------------------------------------")

if capital > 1000:
    print("Stratégie rentable ✅")
else:
    print("Stratégie perdante ❌")
