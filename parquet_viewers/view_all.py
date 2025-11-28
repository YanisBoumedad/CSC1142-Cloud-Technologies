#!/usr/bin/env python3

import sys
import os
import subprocess

VIEWERS = {
    "1": {
        "name": "Agrégations par région",
        "script": "view_by_region.py",
        "description": "Moyennes des prix par région (18 régions)"
    },
    "2": {
        "name": "Agrégations par département",
        "script": "view_by_departement.py",
        "description": "Moyennes des prix par département (96 départements)"
    },
    "3": {
        "name": "Agrégations par date",
        "script": "view_by_date.py",
        "description": "Évolution temporelle des prix moyens"
    },
    "4": {
        "name": "Agrégations département × date",
        "script": "view_by_departement_date.py",
        "description": "Évolution temporelle par département"
    },
    "5": {
        "name": "Agrégations par année",
        "script": "view_by_year.py",
        "description": "Moyennes annuelles des prix"
    },
    "6": {
        "name": "Stations Top/Bottom",
        "script": "view_top_bottom.py",
        "description": "Stations les plus et moins chères"
    },
    "7": {
        "name": "Données détaillées",
        "script": "view_detailed.py",
        "description": "Toutes les stations (dataset complet, volumineux)"
    }
}

def print_menu():
    print("=" * 80)
    print("VISUALISEUR DE DONNÉES PARQUET - CARBURANTS FRANCE")
    print("=" * 80)
    print()
    print("Datasets disponibles:")
    print()

    for key, viewer in sorted(VIEWERS.items()):
        print(f"  [{key}] {viewer['name']}")
        print(f"      {viewer['description']}")
        print()

    print("  [Q] Quitter")
    print()

def run_viewer(script_name):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(script_dir, script_name)

    if not os.path.exists(script_path):
        print(f"Erreur: Script {script_name} introuvable")
        return

    try:
        subprocess.run([sys.executable, script_path], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de l'exécution: {e}")
    except KeyboardInterrupt:
        print("\nInterrompu par l'utilisateur")

def main():
    while True:
        print_menu()
        choice = input("Sélectionnez un dataset (1-7, Q pour quitter): ").strip().upper()

        if choice == 'Q':
            print("\nAu revoir!")
            sys.exit(0)

        if choice in VIEWERS:
            print("\n")
            run_viewer(VIEWERS[choice]["script"])
            print("\n")
            input("Appuyez sur Entrée pour continuer...")
            print("\n" * 2)
        else:
            print("\nChoix invalide. Veuillez sélectionner une option valide.\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrompu par l'utilisateur. Au revoir!")
        sys.exit(0)
