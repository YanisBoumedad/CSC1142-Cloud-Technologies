#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/aggregations/by_year/"

def main():
    print("=" * 80)
    print("AGRÉGATIONS PAR ANNÉE")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}\n")

    try:
        df = pd.read_parquet(GCS_PATH)

        # Filtrer les années None
        df_filtered = df[df['annee'].notna()].copy()
        df_filtered = df_filtered.sort_values('annee')

        print(f"Nombre total de lignes: {df.shape[0]}")
        print(f"Années valides: {df_filtered.shape[0]}")
        print(f"Colonnes: {df.shape[1]}\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        if len(df_filtered) > 0:
            print(f"Période couverte: {int(df_filtered['annee'].min())} - {int(df_filtered['annee'].max())}\n")

        print("Évolution des prix par année:")
        print("=" * 80)

        display_cols = ['annee', 'nombre_stations']
        fuel_cols = [col for col in df.columns if '_moyen' in col or 'avg_' in col]
        display_cols.extend(fuel_cols[:4])

        available_cols = [c for c in display_cols if c in df.columns]
        print(df[available_cols].to_string(index=False))
        print()

        if 'gazole_moyen' in df_filtered.columns or 'avg_gazole' in df_filtered.columns:
            gazole_col = 'gazole_moyen' if 'gazole_moyen' in df_filtered.columns else 'avg_gazole'

            # Filtrer les valeurs non-NaN pour le gazole
            df_gazole = df_filtered[df_filtered[gazole_col].notna()].copy()

            if len(df_gazole) > 1:
                df_gazole['variation_gazole'] = df_gazole[gazole_col].diff()
                df_gazole['variation_pct'] = (df_gazole[gazole_col].pct_change(fill_method=None) * 100).round(2)

                print("Variations annuelles du Gazole (années avec données):")
                print("=" * 80)
                for _, row in df_gazole.iterrows():
                    annee_str = int(row['annee'])
                    if pd.notna(row['variation_gazole']) and pd.notna(row['variation_pct']):
                        print(f"  {annee_str}: {row[gazole_col]:.3f} €/L "
                              f"({row['variation_pct']:+.1f}% / {row['variation_gazole']:+.3f} €)")
                    else:
                        print(f"  {annee_str}: {row[gazole_col]:.3f} €/L (année de référence)")

                print()
                total_variation = df_gazole[gazole_col].iloc[-1] - df_gazole[gazole_col].iloc[0]
                total_pct = ((df_gazole[gazole_col].iloc[-1] / df_gazole[gazole_col].iloc[0]) - 1) * 100

                print(f"Variation totale sur la période (années avec données Gazole):")
                print(f"  Prix initial ({int(df_gazole['annee'].iloc[0])}): {df_gazole[gazole_col].iloc[0]:.3f} €/L")
                print(f"  Prix final ({int(df_gazole['annee'].iloc[-1])}): {df_gazole[gazole_col].iloc[-1]:.3f} €/L")
                print(f"  Évolution: {total_variation:+.3f} €/L ({total_pct:+.1f}%)")
            else:
                print("Pas assez de données Gazole pour calculer les variations")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
