# Parquet Data Viewers

This folder contains Python scripts to easily visualize different Parquet data aggregations stored in Google Cloud Storage.

## Data Structure

Data is organized in the GCS bucket `csc1142-projet` according to this structure:

```
gs://csc1142-projet/processed/carburants/
├── detailed/                           # Complete data from all stations
└── aggregations/
    ├── by_region/                      # Averages by region (13 regions)
    ├── by_departement/                 # Averages by department (97 departments)
    ├── by_date/                        # Time evolution (279 dates from 2007 to 2025)
    ├── by_departement_date/            # Evolution by department and date
    ├── by_year/                        # Annual averages (11 years from 2007 to 2025)
    ├── by_departement_year/            # Averages by department and year
    ├── most_expensive/                 # Most expensive stations (140 stations)
    └── least_expensive/                # Least expensive stations (140 stations)
```

## Available Scripts

### Main menu (recommended)

```bash
python parquet_viewers/view_all.py
```

Interactive menu that allows you to choose which dataset to visualize.

### Individual scripts

1. **view_by_region.py** - Aggregations by region
   ```bash
   python parquet_viewers/view_by_region.py
   ```
   Displays price averages by region (13 French regions).

2. **view_by_departement.py** - Aggregations by department
   ```bash
   python parquet_viewers/view_by_departement.py
   ```
   Displays price averages by department (97 departments).

3. **view_by_date.py** - Time evolution
   ```bash
   python parquet_viewers/view_by_date.py
   ```
   Displays price evolution over time with statistics.

4. **view_by_departement_date.py** - Department × Date
   ```bash
   python parquet_viewers/view_by_departement_date.py
   ```
   Detailed time evolution by department.

5. **view_by_year.py** - Annual averages
   ```bash
   python parquet_viewers/view_by_year.py
   ```
   Displays average prices by year with variations.

6. **view_top_bottom.py** - Extreme stations
   ```bash
   python parquet_viewers/view_top_bottom.py
   ```
   Top 10 most/least expensive stations.

7. **view_detailed.py** - Complete data
   ```bash
   python parquet_viewers/view_detailed.py
   ```
   Displays a sample of detailed data (caution: large dataset).

## Prerequisites

### Python Dependencies

```bash
pip install pandas pyarrow gcsfs
```

These dependencies are already in the project's [requirements.txt](../requirements.txt) file.

### GCP Authentication

Make sure you're authenticated with GCP:

```bash
gcloud auth application-default login
```

## Usage

### Quick Start

```bash
cd /Users/yanis/DCU/Cloud/Cloud-Technologies
python parquet_viewers/view_all.py
```

The interactive menu displays:

```
================================================================================
PARQUET DATA VIEWER - FRENCH FUEL PRICES
================================================================================

Available datasets:

  [1] Aggregations by region
      Price averages by region (18 regions)

  [2] Aggregations by department
      Price averages by department (96 departments)

  [3] Aggregations by date
      Time evolution of average prices

  [4] Department × date aggregations
      Time evolution by department

  [5] Aggregations by year
      Annual average prices

  [6] Top/Bottom stations
      Most and least expensive stations

  [7] Detailed data
      All stations (complete dataset, large)

  [Q] Quit

Select a dataset (1-7, Q to quit):
```

### Output Examples

#### Aggregations by region

```
AGGREGATIONS BY REGION
Shape: 18 regions × 15 columns

Data by region:
region_code  nombre_stations  gazole_moyen  sp95_moyen  sp98_moyen
11           2145             1.789         1.899       1.999
32           1234             1.756         1.876       1.976
...

Region with cheapest Diesel:
  Region 53: 1.723 €/L
```

#### Time evolution

```
TIME AGGREGATIONS (BY DATE)
Period covered: 01/01/2024 → 27/11/2024
Duration: 331 days

Diesel price evolution:
  Initial price: 1.756 €/L
  Final price:   1.812 €/L
  Variation:     +0.056 €/L (+3.2%)
```

## Advanced Usage with Pandas

You can load data directly in your own scripts:

```python
import pandas as pd

# Load data by region
df_region = pd.read_parquet("gs://csc1142-projet/processed/carburants/aggregations/by_region/")

# Filter a specific region
df_idf = df_region[df_region['region_code'] == '11']

# Display prices
print(df_idf[['region_code', 'gazole_moyen', 'sp95_moyen']])

# Create visualizations
import plotly.express as px

fig = px.bar(df_region, x='region_code', y='gazole_moyen',
             title='Diesel Price by Region')
fig.show()
```

## Modifying GCS Paths

If you want to visualize other datasets, modify the `GCS_PATH` variable at the top of each script:

```python
# Example in view_by_region.py
GCS_PATH = "gs://your-bucket/processed/carburants/aggregations/by_region/"
```

## Troubleshooting

### Error: "Permission denied"

Check your GCP authentication:
```bash
gcloud auth application-default login
gcloud config set project regal-sun-478114-q5
```

### Error: "File not found"

Check that Spark jobs have been executed:
```bash
gsutil ls -r gs://csc1142-projet/processed/carburants/aggregations/
```

### Error: "No module named 'gcsfs'"

Install dependencies:
```bash
pip install gcsfs pyarrow pandas
```

## Technical Information

- **Format**: Parquet with Snappy compression
- **Size**: Aggregations are lightweight (KB to a few MB), detailed data is large (several GB)
- **Performance**: Optimized reading thanks to Parquet columnar format
- **Cache**: Pandas uses a local cache to speed up repeated reads

## See Also

- [Spark Pipeline Guide](../spark_jobs/PIPELINE_GUIDE.md) - Complete pipeline documentation
- [Streamlit Dashboard](../visualization/README.md) - Interactive web interface
- [Main README](../README.md) - Project overview
