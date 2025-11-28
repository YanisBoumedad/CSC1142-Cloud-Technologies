#!/usr/bin/env python3

import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

GCS_PATH = "gs://csc1142-projet/processed/carburants/detailed/"

def main():
    print("=" * 80)
    print("DONNÉES DÉTAILLÉES (TOUTES LES STATIONS)")
    print("=" * 80)
    print(f"\nChargement depuis: {GCS_PATH}")
    print("ATTENTION: Ce dataset peut être volumineux (plusieurs millions de lignes)\n")

    try:
        n_rows = input("Nombre de lignes à charger (appuyer sur Entrée pour 1000): ").strip()
        n_rows = int(n_rows) if n_rows else 1000

        print(f"\nChargement des {n_rows} premières lignes...")

        df = pd.read_parquet(GCS_PATH)
        df_sample = df.head(n_rows)

        print(f"\nDataset complet: {len(df):,} lignes × {df.shape[1]} colonnes")
        print(f"Échantillon chargé: {len(df_sample):,} lignes\n")

        print("Colonnes disponibles:")
        for i, (col, dtype) in enumerate(df.dtypes.items(), 1):
            print(f"  {i:2d}. {col:30s} ({dtype})")
        print()

        print(f"Nombre total de stations: {df['id'].nunique():,}")
        print(f"Nombre de régions: {df['region_code'].nunique()}")
        print(f"Nombre de départements: {df['departement'].nunique()}")
        print()

        print("Échantillon des données (20 premières lignes):")
        print("=" * 80)

        display_cols = ['id', 'ville', 'departement', 'region_code']
        fuel_cols = [col for col in df.columns if col in ['gazole', 'sp95', 'sp98', 'e10']]
        display_cols.extend(fuel_cols[:3])

        if 'competitive_gazole' in df.columns:
            display_cols.append('competitive_gazole')
        if 'has_any_anomaly' in df.columns:
            display_cols.append('has_any_anomaly')

        available_cols = [c for c in display_cols if c in df.columns]
        print(df_sample[available_cols].head(20).to_string(index=False))
        print()

        if 'has_any_anomaly' in df.columns:
            anomaly_count = df['has_any_anomaly'].sum()
            anomaly_pct = (anomaly_count / len(df)) * 100
            print(f"Stations avec anomalies: {anomaly_count:,} ({anomaly_pct:.1f}%)")

        if 'competitive_gazole' in df.columns:
            competitive_count = df['competitive_gazole'].sum()
            competitive_pct = (competitive_count / len(df)) * 100
            print(f"Stations compétitives (Gazole < moyenne): {competitive_count:,} ({competitive_pct:.1f}%)")
        print()

        print("Statistiques des prix (sur l'échantillon):")
        print("=" * 80)
        price_cols = [col for col in df_sample.columns if col in ['gazole', 'sp95', 'sp98', 'e10', 'e85', 'gplc']]
        if price_cols:
            print(df_sample[price_cols].describe().round(3))

        print("\nOptions de filtrage:")
        print("  - Par région: df[df['region_code'] == '11']")
        print("  - Par département: df[df['departement'] == '75']")
        print("  - Stations compétitives: df[df['competitive_gazole'] == True]")
        print("  - Sans anomalies: df[df['has_any_anomaly'] == False]")

    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
