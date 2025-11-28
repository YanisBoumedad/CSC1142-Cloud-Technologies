#!/bin/bash
# Script de lancement rapide pour les visualiseurs Parquet

cd "$(dirname "$0")/.."

echo "Lancement du visualiseur de données Parquet..."
echo ""

python3 parquet_viewers/view_all.py
