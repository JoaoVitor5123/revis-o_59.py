# Centímetros, milímetros e quilômetros.
# Mostre todos os resultados formatados.
# Exemplo: 1.5m → 150cm | 1500mm | 0.0015km.
m = float(input("Digite um valor em metros: "))
cm = m * 100
mm = m * 1000
km = m / 1000
print(f"{m}m → {cm}cm | {mm}mm | {km}km")
