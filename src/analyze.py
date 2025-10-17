import pandas as pd 

df = pd.read_csv("../data/telemetry.csv", parse_dates=["timestamp"])
print("Podaci ucitani:\n")
print(df.head())

avg_speed = df["speed_kmh"].mean()     # (mean) funckija za prosecno izracunavanje
brake_count = df["brake"].sum()    # za ukupan broj kocenja u voznji, sabiranje 0 i 1 (suma)
max_temp = df["temp"].max()      # trazenje najvece vrednosti (max)

print("Osnovne metrike voznje: ")
print(f"Prosecna brzina: {avg_speed:.2f} km/h") 
print(f"Ukupan broj kocenja: {brake_count}")
print(f"Maksimalna temperatura: {max_temp} °C")