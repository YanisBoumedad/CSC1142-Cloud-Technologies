#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/aggregations/by_region/"

def main():
    print("=" * 80)
    print("AGRÉGATIONS PAR RÉGION")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}\n")

    try:
        df = pd.read_parquet(GCS_PATH)

        # Filtrer les régions None
        df_filtered = df[df['region_code'].notna() & (df['region_code'] != 'None')].copy()
        df_other = df[df['region_code'].isna() | (df['region_code'] == 'None')]

        print(f"Nombre total de lignes: {df.shape[0]}")
        print(f"Régions valides: {df_filtered.shape[0]}")
        if len(df_other) > 0:
            print(f"Stations sans région: {df_other['nombre_stations'].sum():,}")
        print(f"Colonnes: {df.shape[1]}\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        print("Données par région:")
        print("=" * 80)

        display_cols = ['region_code', 'nombre_stations']
        fuel_cols = [col for col in df.columns if '_moyen' in col or 'avg_' in col]
        display_cols.extend(fuel_cols[:4])

        available_cols = [c for c in display_cols if c in df_filtered.columns]
        print(df_filtered[available_cols].sort_values('region_code').to_string(index=False))
        print()

        print("Statistiques descriptives (régions valides uniquement):")
        print("=" * 80)
        numeric_cols = df_filtered.select_dtypes(include=['float64', 'int64']).columns
        print(df_filtered[numeric_cols].describe().round(3))

        print("\nRégion avec le Gazole le moins cher:")
        if 'gazole_moyen' in df_filtered.columns or 'avg_gazole' in df_filtered.columns:
            gazole_col = 'gazole_moyen' if 'gazole_moyen' in df_filtered.columns else 'avg_gazole'
            df_valid = df_filtered[df_filtered[gazole_col].notna()]
            if len(df_valid) > 0:
                cheapest = df_valid.loc[df_valid[gazole_col].idxmin()]
                print(f"  Région {cheapest['region_code']}: {cheapest[gazole_col]:.3f} €/L")

        print("\nRégion avec le Gazole le plus cher:")
        if 'gazole_moyen' in df_filtered.columns or 'avg_gazole' in df_filtered.columns:
            gazole_col = 'gazole_moyen' if 'gazole_moyen' in df_filtered.columns else 'avg_gazole'
            df_valid = df_filtered[df_filtered[gazole_col].notna()]
            if len(df_valid) > 0:
                most_expensive = df_valid.loc[df_valid[gazole_col].idxmax()]
                print(f"  Région {most_expensive['region_code']}: {most_expensive[gazole_col]:.3f} €/L")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
