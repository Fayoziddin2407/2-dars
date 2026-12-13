summa = float(input("Kredit summasi: "))
foiz = float(input("Yillik foiz: "))
oylar = int(input("Oylar soni: "))

oylik = (summa + summa * foiz / 100) / oylar

print("-" * 30)
print("       KREDIT CHEKI")
print("-" * 30)
print("Summa:", summa)
print("Foiz:", foiz, "%")
print("Oylar:", oylar)
print("-" * 30)
print("Oylik to'lov:", round(oylik, 2))
print("-" * 30)