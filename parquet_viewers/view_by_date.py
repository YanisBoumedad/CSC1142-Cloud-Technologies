#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/aggregations/by_date/"

def main():
    print("=" * 80)
    print("AGRÉGATIONS TEMPORELLES (PAR DATE)")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}\n")

    try:
        df = pd.read_parquet(GCS_PATH)

        date_col = 'prix_maj_date' if 'prix_maj_date' in df.columns else 'date'
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
            # Filtrer les dates valides
            df_filtered = df[df[date_col].notna()].copy()
            df_filtered = df_filtered.sort_values(date_col)
        else:
            df_filtered = df.copy()

        print(f"Nombre total de lignes: {df.shape[0]}")
        print(f"Dates valides: {len(df_filtered)}")
        print(f"Colonnes: {df.shape[1]}\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        if date_col in df_filtered.columns and len(df_filtered) > 0:
            date_min = df_filtered[date_col].min()
            date_max = df_filtered[date_col].max()
            print(f"Période couverte: {date_min.strftime('%d/%m/%Y')} → {date_max.strftime('%d/%m/%Y')}")
            print(f"Durée: {(date_max - date_min).days} jours\n")

        print("Premières 10 dates:")
        print("=" * 80)
        display_cols = [date_col] if date_col in df_filtered.columns else []
        display_cols.append('nombre_stations')
        fuel_cols = [col for col in df_filtered.columns if '_moyen' in col or 'avg_' in col]
        display_cols.extend(fuel_cols[:4])

        available_cols = [c for c in display_cols if c in df_filtered.columns]
        print(df_filtered[available_cols].head(10).to_string(index=False))
        print()

        print("Dernières 10 dates:")
        print("=" * 80)
        print(df_filtered[available_cols].tail(10).to_string(index=False))
        print()

        if 'gazole_moyen' in df_filtered.columns or 'avg_gazole' in df_filtered.columns:
            gazole_col = 'gazole_moyen' if 'gazole_moyen' in df_filtered.columns else 'avg_gazole'

            # Filtrer les données avec prix gazole valides
            df_gazole = df_filtered[df_filtered[gazole_col].notna()].copy()

            if len(df_gazole) > 0:
                prix_initial = df_gazole[gazole_col].iloc[0]
                prix_final = df_gazole[gazole_col].iloc[-1]
                variation = prix_final - prix_initial
                variation_pct = (variation / prix_initial) * 100

                print("Évolution du prix du Gazole (dates avec données):")
                print(f"  Prix initial: {prix_initial:.3f} €/L ({df_gazole[date_col].iloc[0].strftime('%d/%m/%Y')})")
                print(f"  Prix final:   {prix_final:.3f} €/L ({df_gazole[date_col].iloc[-1].strftime('%d/%m/%Y')})")
                print(f"  Variation:    {variation:+.3f} €/L ({variation_pct:+.1f}%)")
                print()

                prix_min = df_gazole[gazole_col].min()
                prix_max = df_gazole[gazole_col].max()
                date_min_prix = df_gazole.loc[df_gazole[gazole_col].idxmin(), date_col]
                date_max_prix = df_gazole.loc[df_gazole[gazole_col].idxmax(), date_col]

                print("Prix extrêmes:")
                print(f"  Prix minimum: {prix_min:.3f} €/L le {date_min_prix.strftime('%d/%m/%Y')}")
                print(f"  Prix maximum: {prix_max:.3f} €/L le {date_max_prix.strftime('%d/%m/%Y')}")
            else:
                print("Aucune donnée Gazole disponible")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
