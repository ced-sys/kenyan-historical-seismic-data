# Methodology

## 1. Station Selection and Data Availability

The study began by identifying five seismic stations within the GEOFON network:

- GE.KIBK
- GE.KMBO
- GE.LODK
- GE.MNAI
- GE.NAI

Historical waveform availability was queried through the GEOFON FDSN Availability Web Service.

The returned availability records were saved as individual text files for each station. These records were examined to establish the available time coverage and identify suitable historical periods for waveform retrieval.

**Important:** Availability records represent waveform data segments and channel availability. They do not represent individual earthquake events.

## 2. Waveform Data Retrieval

Waveform data were retrieved through the GEOFON FDSN Web Services using the `fdsnwsscripts` utility.

The selected retrieval periods were:

| Station | Start date (UTC) | End date (UTC) |
|---|---|---|
| KIBK | 2012-01-01 00:00 | 2012-01-02 00:00 |
| KMBO | 1996-01-01 00:00 | 1996-01-02 00:00 |
| LODK | 2012-01-01 00:00 | 2012-01-02 00:00 |
| MNAI | 2007-01-01 00:00 | 2007-01-02 00:00 |
| NAI | 1995-05-01 00:00 | 1995-05-02 00:00 |

The network was specified as `GE`. Wildcard selections were used for location and channel codes to request the available channels for each station during the selected periods.

The retrieved waveform files were stored in MiniSEED format.

## 3. Waveform Inspection

ObsPy was used to read the downloaded MiniSEED files.

The inspection workflow provides information about:

- Trace identifiers and channel components.
- Sampling rates.
- Number of samples.
- Start and end times.
- Recording duration.
- Gaps and overlaps.
- Basic amplitude statistics.

The `inspect_mseed.py` script also supports generating plots of raw demeaned traces and optionally filtered traces.

Filtering parameters must be selected with consideration of each trace's sampling rate and Nyquist frequency.

## 4. Waveform Visualisation

The `plot_waveforms.py` script reads the retrieved MiniSEED files using ObsPy.

For each file, the script:

1. Reads the MiniSEED waveform data.
2. Displays the stream information.
3. Generates a relative-time waveform plot.
4. Saves the resulting plot as a PNG image.

The generated figures are stored in `results/waveform_plots/`.

## 5. Current Scope

This project documents historical waveform availability investigation, data retrieval, waveform inspection and visualisation.

It does not yet implement automated earthquake detection, event classification, phase picking or seismic source analysis.

These activities are potential extensions of the workflow.

## 6. Software and Services

- **GEOFON FDSN Web Services:** Waveform availability and data retrieval.
- **ObsPy:** Reading and inspecting seismic waveform data.
- **Python:** Workflow implementation.
- **NumPy:** Numerical operations and amplitude statistics.
- **Matplotlib:** Waveform visualisation.
