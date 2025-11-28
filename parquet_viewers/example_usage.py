#!/usr/bin/env python3

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

GCS_BUCKET = "gs://csc1142-projet/processed/carburants/aggregations"

def exemple_1_region():
    print("=" * 80)
    print("EXEMPLE 1: Analyse par région")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/by_region/")

    print(f"\nNombre de régions: {len(df)}")
    print("\nTop 5 régions les moins chères (Gazole):")

    if 'gazole_moyen' in df.columns:
        gazole_col = 'gazole_moyen'
    elif 'avg_gazole' in df.columns:
        gazole_col = 'avg_gazole'
    else:
        print("Colonne gazole non trouvée")
        return

    top5 = df.nsmallest(5, gazole_col)[['region_code', gazole_col]]
    print(top5.to_string(index=False))

    moyenne_nationale = df[gazole_col].mean()
    print(f"\nMoyenne nationale: {moyenne_nationale:.3f} €/L")

    return df

def exemple_2_evolution():
    print("\n" + "=" * 80)
    print("EXEMPLE 2: Évolution temporelle")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/by_date/")

    date_col = 'prix_maj_date' if 'prix_maj_date' in df.columns else 'date'
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.sort_values(date_col)

    print(f"\nPériode: {df[date_col].min().strftime('%d/%m/%Y')} → {df[date_col].max().strftime('%d/%m/%Y')}")
    print(f"Nombre de jours: {len(df)}")

    if 'gazole_moyen' in df.columns:
        gazole_col = 'gazole_moyen'
    elif 'avg_gazole' in df.columns:
        gazole_col = 'avg_gazole'
    else:
        print("Colonne gazole non trouvée")
        return

    variation = df[gazole_col].iloc[-1] - df[gazole_col].iloc[0]
    variation_pct = (variation / df[gazole_col].iloc[0]) * 100

    print(f"\nÉvolution du Gazole:")
    print(f"  Prix initial: {df[gazole_col].iloc[0]:.3f} €/L")
    print(f"  Prix final:   {df[gazole_col].iloc[-1]:.3f} €/L")
    print(f"  Variation:    {variation:+.3f} €/L ({variation_pct:+.1f}%)")

    return df

def exemple_3_departement():
    print("\n" + "=" * 80)
    print("EXEMPLE 3: Comparaison de départements")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/by_departement/")

    departements_analyse = ['75', '13', '59', '69', '33']
    df_selection = df[df['departement'].isin(departements_analyse)]

    print(f"\nComparaison des départements {departements_analyse}:")

    if 'gazole_moyen' in df.columns:
        gazole_col = 'gazole_moyen'
    elif 'avg_gazole' in df.columns:
        gazole_col = 'avg_gazole'
    else:
        print("Colonne gazole non trouvée")
        return

    display_cols = ['departement', 'region_code', gazole_col, 'nombre_stations']
    available_cols = [c for c in display_cols if c in df_selection.columns]
    print(df_selection[available_cols].sort_values(gazole_col).to_string(index=False))

    return df_selection

def exemple_4_top_stations():
    print("\n" + "=" * 80)
    print("EXEMPLE 4: Top 5 stations les moins chères")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/least_expensive/")

    print(f"\nNombre total de stations: {len(df)}")

    if 'gazole' in df.columns:
        df_sorted = df.sort_values('gazole').head(5)
        display_cols = ['ville', 'departement', 'region_code', 'gazole']
        available_cols = [c for c in display_cols if c in df_sorted.columns]
        print("\nTop 5 stations:")
        print(df_sorted[available_cols].to_string(index=False))

    return df

def exemple_5_visualisation():
    print("\n" + "=" * 80)
    print("EXEMPLE 5: Visualisation interactive (Plotly)")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/by_region/")

    if 'gazole_moyen' in df.columns:
        gazole_col = 'gazole_moyen'
    elif 'avg_gazole' in df.columns:
        gazole_col = 'avg_gazole'
    else:
        print("Colonne gazole non trouvée")
        return

    print("\nCréation d'un graphique en barres des prix par région...")

    fig = px.bar(
        df.sort_values(gazole_col),
        x='region_code',
        y=gazole_col,
        title='Prix du Gazole par Région',
        labels={gazole_col: 'Prix (€/L)', 'region_code': 'Code Région'},
        color=gazole_col,
        color_continuous_scale='RdYlGn_r'
    )

    output_file = "parquet_viewers/prix_par_region.html"
    fig.write_html(output_file)
    print(f"Graphique sauvegardé dans: {output_file}")
    print("Ouvrez ce fichier dans votre navigateur pour voir la visualisation interactive")

    return fig

def exemple_6_statistiques_avancees():
    print("\n" + "=" * 80)
    print("EXEMPLE 6: Statistiques avancées")
    print("=" * 80)

    df = pd.read_parquet(f"{GCS_BUCKET}/by_departement/")

    if 'gazole_moyen' in df.columns:
        gazole_col = 'gazole_moyen'
    elif 'avg_gazole' in df.columns:
        gazole_col = 'avg_gazole'
    else:
        print("Colonne gazole non trouvée")
        return

    print("\nStatistiques descriptives du Gazole:")
    stats = df[gazole_col].describe()
    print(stats)

    q1 = df[gazole_col].quantile(0.25)
    q3 = df[gazole_col].quantile(0.75)
    iqr = q3 - q1

    print(f"\nAnalyse de distribution:")
    print(f"  Premier quartile (Q1):  {q1:.3f} €/L")
    print(f"  Médiane (Q2):           {df[gazole_col].median():.3f} €/L")
    print(f"  Troisième quartile (Q3): {q3:.3f} €/L")
    print(f"  Écart interquartile:    {iqr:.3f} €/L")

    outlier_threshold_low = q1 - 1.5 * iqr
    outlier_threshold_high = q3 + 1.5 * iqr
    outliers = df[(df[gazole_col] < outlier_threshold_low) | (df[gazole_col] > outlier_threshold_high)]

    print(f"\nDépartements avec prix aberrants: {len(outliers)}")
    if len(outliers) > 0:
        print(outliers[['departement', gazole_col]].to_string(index=False))

    return df

def main():
    print("\n" + "=" * 80)
    print("EXEMPLES D'UTILISATION DES DONNÉES PARQUET")
    print("=" * 80)
    print("\nCe script démontre différentes façons d'analyser les données.")
    print("Vous pouvez adapter ces exemples pour vos propres analyses.\n")

    try:
        exemple_1_region()

        exemple_2_evolution()

        exemple_3_departement()

        exemple_4_top_stations()

        exemple_5_visualisation()

        exemple_6_statistiques_avancees()

        print("\n" + "=" * 80)
        print("FIN DES EXEMPLES")
        print("=" * 80)
        print("\nPour plus d'informations, consultez:")
        print("  - README.md dans ce dossier")
        print("  - Documentation Pandas: https://pandas.pydata.org/docs/")
        print("  - Documentation Plotly: https://plotly.com/python/")

    except Exception as e:
        print(f"\nErreur: {e}")
        print("\nAssurez-vous d'être authentifié avec GCP:")
        print("  gcloud auth application-default login")

if __name__ == "__main__":
    main()
