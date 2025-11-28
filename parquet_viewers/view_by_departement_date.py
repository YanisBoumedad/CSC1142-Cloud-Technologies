#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/aggregations/by_departement_date/"

def main():
    print("=" * 80)
    print("AGRÉGATIONS DÉPARTEMENT × DATE")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}\n")

    try:
        df = pd.read_parquet(GCS_PATH)

        date_col = 'date' if 'date' in df.columns else 'prix_maj_date'
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col])
            df = df.sort_values(['departement', date_col])

        print(f"Shape: {df.shape[0]:,} lignes × {df.shape[1]} colonnes\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        print(f"Nombre de départements: {df['departement'].nunique()}")
        if date_col in df.columns:
            print(f"Nombre de dates: {df[date_col].nunique()}")
            date_min = df[date_col].min()
            date_max = df[date_col].max()
            print(f"Période: {date_min.strftime('%d/%m/%Y')} → {date_max.strftime('%d/%m/%Y')}\n")

        print("Exemple: département 75 (Paris) - Premières dates:")
        print("=" * 80)
        df_75 = df[df['departement'] == '75']
        if not df_75.empty:
            display_cols = ['departement', date_col]
            fuel_cols = [col for col in df.columns if '_moyen' in col or 'avg_' in col]
            display_cols.extend(fuel_cols[:3])
            display_cols.append('nombre_stations')

            available_cols = [c for c in display_cols if c in df.columns]
            print(df_75[available_cols].head(10).to_string(index=False))
        else:
            print("  Aucune donnée pour le département 75")
        print()

        print("Exemple: département 13 (Bouches-du-Rhône) - Premières dates:")
        print("=" * 80)
        df_13 = df[df['departement'] == '13']
        if not df_13.empty:
            print(df_13[available_cols].head(10).to_string(index=False))
        else:
            print("  Aucune donnée pour le département 13")
        print()

        print("Départements avec le plus de données:")
        dept_counts = df['departement'].value_counts().head(10)
        for dept, count in dept_counts.items():
            print(f"  Département {dept}: {count:,} enregistrements")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
