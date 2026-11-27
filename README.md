# Historical Seismic Waveform Retrieval and Visualisation Using GEOFON

## Overview

This project explores the retrieval and visualisation of historical seismic waveform data from the GEOFON seismic network using the FDSN Web Services.

The workflow focuses on five seismic stations in Kenya: KIBK, KMBO, LODK, MNAI and NAI. Historical waveform availability was examined before retrieving selected 24-hour waveform windows for inspection and visualisation.

## Objectives

- Examine historical waveform availability across selected seismic stations.
- Retrieve waveform data through GEOFON FDSN Web Services.
- Inspect MiniSEED waveform metadata using ObsPy.
- Generate waveform visualisations for the selected stations.

## Selected Stations and Retrieval Periods

| Network | Station | Retrieval date |
|---|---|---|
| GE | KIBK | 2012-01-01 |
| GE | KMBO | 1996-01-01 |
| GE | LODK | 2012-01-01 |
| GE | MNAI | 2007-01-01 |
| GE | NAI | 1995-05-01 |

Each retrieval covers a 24-hour period.

## Repository Structure

```text
geofon-historical-seismic-data/
├── README.md
├── requirements.txt
├── .gitignore
├── scripts/
│   ├── plot_waveforms.py
│   └── inspect_mseed.py
├── inventory/
│   └── station_availability/
├── results/
│   └── waveform_plots/
└── docs/
    └── methodology.md
```

## Technologies

- Python
- ObsPy
- NumPy
- Matplotlib
- GEOFON FDSN Web Services
- MiniSEED

## Workflow

1. Query historical waveform availability for the selected stations.
2. Identify suitable retrieval periods.
3. Download waveform data in MiniSEED format.
4. Inspect waveform metadata and data characteristics.
5. Generate waveform plots for visual examination.

## Results

The repository contains waveform visualisations for the five selected stations. The availability records document the historical data coverage returned by the GEOFON service.

**Note:** Availability records describe waveform data availability, not the number of earthquake events. Event detection and seismic event classification have not yet been performed in this workflow.

## Future Work

- Systematic waveform quality assessment.
- Signal preprocessing and filtering.
- STA/LTA-based seismic event detection.
- Candidate event extraction and validation.
- Cross-station comparison.

## Data Source

GEOFON Data Centre – GFZ German Research Centre for Geosciences.

https://geofon.gfz.de/

## Acknowledgements

Waveform data were accessed through the GEOFON FDSN Web Services. ObsPy was used for seismic waveform reading and visualisation.
