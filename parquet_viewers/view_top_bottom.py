#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH_TOP = "gs://csc1142-projet/processed/carburants/aggregations/most_expensive/"
GCS_PATH_BOTTOM = "gs://csc1142-projet/processed/carburants/aggregations/least_expensive/"

def main():
    print("=" * 80)
    print("STATIONS LES PLUS / MOINS CHÈRES")
    print("=" * 80)

    try:
        print(f"\nChargement des stations les plus chères depuis: {GCS_PATH_TOP}")
        df_top = pd.read_parquet(GCS_PATH_TOP)
        print(f"  {df_top.shape[0]} stations chargées\n")

        print(f"Chargement des stations les moins chères depuis: {GCS_PATH_BOTTOM}")
        df_bottom = pd.read_parquet(GCS_PATH_BOTTOM)
        print(f"  {df_bottom.shape[0]} stations chargées\n")

        print("Colonnes disponibles (stations chères):")
        for i, (col, dtype) in enumerate(df_top.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        print("TOP 10 STATIONS LES PLUS CHÈRES (Gazole):")
        print("=" * 80)

        display_cols = ['rank', 'ville', 'departement', 'region_code', 'gazole']
        available_cols = [c for c in display_cols if c in df_top.columns]

        if 'gazole' in df_top.columns:
            df_top_sorted = df_top.sort_values('gazole', ascending=False).head(10)
        else:
            df_top_sorted = df_top.head(10)

        for idx, row in df_top_sorted.iterrows():
            rank = row.get('rank', '-')
            ville = row.get('ville', 'N/A')
            dept = row.get('departement', 'N/A')
            region = row.get('region_code', 'N/A')
            prix = row.get('gazole', 0)
            print(f"  {rank:2d}. {ville:30s} (Dép. {dept}, Région {region}) → {prix:.3f} €/L")

        print()
        print("TOP 10 STATIONS LES MOINS CHÈRES (Gazole):")
        print("=" * 80)

        if 'gazole' in df_bottom.columns:
            df_bottom_sorted = df_bottom.sort_values('gazole', ascending=True).head(10)
        else:
            df_bottom_sorted = df_bottom.head(10)

        for idx, row in df_bottom_sorted.iterrows():
            rank = row.get('rank', '-')
            ville = row.get('ville', 'N/A')
            dept = row.get('departement', 'N/A')
            region = row.get('region_code', 'N/A')
            prix = row.get('gazole', 0)
            print(f"  {rank:2d}. {ville:30s} (Dép. {dept}, Région {region}) → {prix:.3f} €/L")

        print()
        print("Statistiques:")
        if 'gazole' in df_top.columns and 'gazole' in df_bottom.columns:
            ecart = df_top['gazole'].max() - df_bottom['gazole'].min()
            print(f"  Prix le plus élevé:  {df_top['gazole'].max():.3f} €/L")
            print(f"  Prix le plus bas:    {df_bottom['gazole'].min():.3f} €/L")
            print(f"  Écart max:           {ecart:.3f} €/L")

        print(f"\n  Régions représentées (top): {df_top['region_code'].nunique()}")
        print(f"  Régions représentées (bottom): {df_bottom['region_code'].nunique()}")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
