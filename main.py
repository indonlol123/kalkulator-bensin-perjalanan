"""CLI Python kalkulator bensin perjalanan: liter perlu dan biaya dari jarak dan konsumsi kendaraan."""
import argparse
def bensin(jarak_km,km_per_liter,harga_per_liter):
    liter=jarak_km/km_per_liter; return liter,liter*harga_per_liter
def main():
    p=argparse.ArgumentParser(description="Bensin perjalanan"); p.add_argument("jarak",type=float); p.add_argument("konsumsi",type=float); p.add_argument("harga",type=float); a=p.parse_args()
    liter,biaya=bensin(a.jarak,a.konsumsi,a.harga); print(f"Bensin perlu: {liter:.2f} liter\nBiaya: Rp{biaya:,.0f}")
if __name__=="__main__": main()
