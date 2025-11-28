#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/aggregations/by_departement/"

def main():
    print("=" * 80)
    print("AGRÉGATIONS PAR DÉPARTEMENT")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}\n")

    try:
        df = pd.read_parquet(GCS_PATH)

        print(f"Shape: {df.shape[0]} départements × {df.shape[1]} colonnes\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        print("Top 20 départements (tri par département):")
        print("=" * 80)

        display_cols = ['departement', 'region_code', 'nombre_stations']
        fuel_cols = [col for col in df.columns if '_moyen' in col or 'avg_' in col]
        display_cols.extend(fuel_cols[:3])

        available_cols = [c for c in display_cols if c in df.columns]
        print(df[available_cols].sort_values('departement').head(20).to_string(index=False))
        print()

        print("Statistiques par département:")
        print("=" * 80)
        print(f"Nombre total de départements: {df['departement'].nunique()}")
        print(f"Nombre total de stations: {df['nombre_stations'].sum():,.0f}")
        print(f"Moyenne stations/département: {df['nombre_stations'].mean():.1f}")
        print()

        if 'gazole_moyen' in df.columns or 'avg_gazole' in df.columns:
            gazole_col = 'gazole_moyen' if 'gazole_moyen' in df.columns else 'avg_gazole'

            print("Top 5 départements GAZOLE le moins cher:")
            top5_cheap = df.nsmallest(5, gazole_col)[['departement', 'region_code', gazole_col]]
            for idx, row in top5_cheap.iterrows():
                print(f"  {row['departement']} (région {row['region_code']}): {row[gazole_col]:.3f} €/L")

            print("\nTop 5 départements GAZOLE le plus cher:")
            top5_exp = df.nlargest(5, gazole_col)[['departement', 'region_code', gazole_col]]
            for idx, row in top5_exp.iterrows():
                print(f"  {row['departement']} (région {row['region_code']}): {row[gazole_col]:.3f} €/L")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
