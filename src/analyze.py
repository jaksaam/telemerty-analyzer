import pandas as pd 
from pathlib import Path   #umesto stringova bibiloteka koja koristi path objekte
import json  # biblioteka za citanje i pisanje json formata, za snimanje KPI metrika u json fajl
import matplotlib.pyplot as plt  # za kreiranje, crtanje grafika i dijagrama, vizuelizaijca podataka i plt je standardni alias za matpl...

ROOT = Path(__file__).resolve().parents[1]   #konfiguracija putanja root i folderi
DATA_PATH = ROOT / "data" / "telemetry.csv"
OUT_DIR = ROOT / "out"
OUT_DIR.mkdir(parents=True, exist_ok=True) # exist da ne izbaci gresku ako out vec postoji i kreiranje foldera ako ga nema

def load_data(path: Path) -> pd.DataFrame:  # ova funkcija ce nam vratiti data frame objekat ili ti onu nasu tabelu znaci preko path nam je putanja
    return pd.read_csv(path, parse_dates=["timestamp"])  # pandas funkcija za citanje CSV fajlova pa putanja i onda parametar za izbacivanje dataframe-a u DATETIME objektu, a ne u string i onda se mozemo jos sluziti raznoraznim funkcijama

def compute_kpis(df: pd.DataFrame) -> dict: #racunanje kpis ulazni parametar nam je data frame i da nam izbaci dicitionary(kljuc, vrednost sa parovima)
    return{
        "rows": len(df),   # broj redova u dataframe-u
        "avg_speed": float(df["speed_kmh"].mean()),
        "max_speed": float(df["speed_kmh"].max()),
        "brake_count": int(df["brake"].sum()),
        "max_temp": float(df["temp"].max()),
        "duration": str(df["timestamp"].max() - df["timestamp"].min())
    }

def save_kips(kpis: dict, out_dir: Path):
    csv_path = out_dir / "kips_summary.csv"
    json_path = out_dir / "kips_summary.json"
    pd.DataFrame(list(kpis.items()), columns=["metric", "value"]).to_csv(csv_path, index=False)                       #citanje csv bez nepotrebnih kolona index=false, list uzima kpi sve iteme to je sigurnosna mera i kolone metric imena i value vrednosti
    with open(json_path, "w", encoding="utf-8") as fh:          # automatski zatvara fajl kada zavrsavamo, putanja w je write mode pisanje - brise postojeci fajl, podrska srpskih slova i fh je rucka ka fajlu
        json.dump(kpis, fh, indent=2)  #snimanje dict sa uvlavenjem(indent=2)
        print(f"Saved KPI CSV to {csv_path}")
        print(f"Saved KPI JSON to {json_path}")

def plot_speed_temp(df: pd.DataFrame, out_dir: Path): 
    fig, ax1 = plt.subplots(figsize=(10,4))  # fig figura(platno slike), ax1 prvi set osa x,y i velicina slike 10 sirina 4 inca visina 
    ax1.plot(df["timestamp"], df["speed_kmh"], label="speed_kmh")
    ax1.set_xlabel("timestamp")
    ax1.set_ylabel("speed_kmh (km/h)")
    ax2 = ax1.twinx()
    ax2.plot(df["timestamp"], df["temp"], color="orange", label="temp")
    ax2.set_ylabel("temp (°C)")
    fig.tight_layout()  # optimalno koriscenje prostora da nema nepotrebnih rupica
    png_path = out_dir / "speed_temp.png" #  putanja do grafika 
    fig.savefig(png_path)  # cuvanje
    plt.close(fig)  #zatvaranje figure da ne curi memorija
    print(f"Saved plot to {png_path}")

if __name__ == "__main__":  # kada pokrecemo program da se ne pokrece ceo program automatski nego mozemo funkcije uvesti bez pokretanja programa
    df = load_data(DATA_PATH)     #data frame sa podacima, znaci ucitavanje csv i parisranje timestamp i putanja datapath
    print("Podaci ucitani:\n")
    print(df.head().to_string(index=False))   #head - uzima prvih 5 redova dataframe, pretvara u string(tekst) i da ne prikazuje brojeve redova

    kpis = compute_kpis(df) #pozivanje funkcije koja racuna sve metrike
    print("\nOsnovne metrike voznje:")
    for k, v in kpis.items():
        print(f"{k}: {v}")

    save_kips(kpis, OUT_DIR)   #snimanje KPI-jeva
    plot_speed_temp(df, OUT_DIR)  # pokretanje grafika


