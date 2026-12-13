masofa=float(input("Masofa (km): "))
soat=int(input("Soat: "))
daqiqa=int(input("Daqiqa: "))

vaqt=soat+daqiqa/60

tezlik_kmh=masofa/vaqt
tezlik_ms=tezlik_kmh*1000/3600

print("Tezlik:", tezlik_kmh, "km/soat")
print("Tezlik:", tezlik_ms, "m/s")