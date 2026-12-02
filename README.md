# Kenyan Historical Seismic Data

A Python-based tool for retrieving, inspecting and visualising historical seismic waveform data from the [GEOFON Data Centre](https://geofon.gfz.de/).

The project uses FDSN web services and ObsPy to retrieve seismic waveform data in MiniSEED format. Although the repository focuses on Kenyan seismic stations, the downloader can also be used with other stations and networks supported by the selected FDSN provider.

## Features

- Retrieve historical seismic waveforms using network, station and date parameters.
- Query archive availability before attempting waveform retrieval.
- Save waveform data in MiniSEED format.
- Inspect waveform metadata and apply optional band-pass filtering.
- Automatically generate waveform plots from downloaded MiniSEED files.

## Requirements

- Python (use a version supported by ObsPy on your operating system).
- Git.
- Internet connection.

Dependencies are listed in `requirements.txt`.

## Installation

### 1. Clone the repository

**Recommended: SSH**

```bash
git clone git@github.com:ced-sys/kenyan-historical-seismic-data.git
cd kenyan-historical-seismic-data
```

SSH cloning requires an SSH key configured with your GitHub account. See [Connecting to GitHub with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

**Alternative: HTTPS**

```bash
git clone https://github.com/ced-sys/kenyan-historical-seismic-data.git
cd kenyan-historical-seismic-data
```

HTTPS can be used without configuring SSH keys when cloning a public repository.

### 2. Create a virtual environment

A virtual environment isolates the project's Python dependencies from other Python installations.

**Windows – PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows – Command Prompt:**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS and Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

With the virtual environment activated:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The main dependencies are:

- ObsPy
- NumPy
- Matplotlib

## Downloading Waveforms

The waveform downloader is located in:

```text
scripts/download_waveforms.py
```

It retrieves waveform data through the FDSN dataselect service.

### Basic example

The following command downloads one day of waveform data from station KIBK:

```bash
python scripts/download_waveforms.py \
    --network GE \
    --station KIBK \
    --start 2012-01-01 \
    --end 2012-01-02
```

For Windows PowerShell or Command Prompt, the command can be entered on one line:

```powershell
python scripts/download_waveforms.py --network GE --station KIBK --start 2012-01-01 --end 2012-01-02
```

**Date convention:** The start date is inclusive, while the end date is exclusive. Therefore, the example above requests data from 1 January up to, but not including, 2 January 2012.

### Command-line options

| Argument | Description | Default |
|---|---|---|
| `--network` | Seismic network code | Required |
| `--station` | Seismic station code | Required |
| `--start` | Start date (`YYYY-MM-DD`) | Required |
| `--end` | End date (`YYYY-MM-DD`, exclusive) | Required |
| `--location` | SEED location code | `*` |
| `--channel` | Channel selection | `BH*` |
| `--provider` | FDSN data provider | `https://geofon.gfz.de` |
| `--output` | Output directory | `data/waveforms` |
| `--skip-availability` | Skip the archive availability check | Disabled |

For example, to download data from another station:

```bash
python scripts/download_waveforms.py \
    --network GE \
    --station LODK \
    --start 2012-01-01 \
    --end 2012-01-02
```

To view all available options:

```bash
python scripts/download_waveforms.py --help
```

## Output Structure

Downloaded waveforms are saved in MiniSEED format in:

```text
data/waveforms/
```

Files follow this naming convention:

```text
NETWORK_STATION_STARTDATE_ENDDATE.mseed
```

For example:

```text
GE_KIBK_2012-01-01_2012-01-02.mseed
```

## Inspecting MiniSEED Files

The project includes an individual waveform inspection utility:

```text
scripts/inspect_mseed.py
```

To inspect a downloaded waveform:

```bash
python scripts/inspect_mseed.py data/waveforms/GE_KIBK_2012-01-01_2012-01-02.mseed
```

The script reads the MiniSEED file using ObsPy, reports its trace metadata and generates an inspection plot.

Optional band-pass filter corners can be specified in Hz:

```bash
python scripts/inspect_mseed.py data/waveforms/GE_KIBK_2012-01-01_2012-01-02.mseed --fmin 1 --fmax 10
```

The default frequency corners are 1 Hz and 20 Hz. Filter settings should be selected with consideration of the sampling rate and Nyquist frequency.

## Plotting Waveforms

The project also includes an automated waveform plotting utility:

```text
scripts/plot_waveforms.py
```

Run it from the repository root:

```bash
python scripts/plot_waveforms.py
```

The script:

1. Searches `data/waveforms/` for files with the `.mseed` extension.
2. Reads each file using ObsPy.
3. Prints the waveform trace information.
4. Generates relative-time waveform plots.
5. Saves the plots in `waveform_plots/`.

Each plot uses the corresponding MiniSEED filename with a `.png` extension.

For example:

```text
data/waveforms/GE_KIBK_2012-01-01_2012-01-02.mseed
```

Produces:

```text
waveform_plots/GE_KIBK_2012-01-01_2012-01-02.png
```

All matching MiniSEED files are processed in a single execution. If no files are found, the script reports that no MiniSEED files are available.

## Working with ObsPy

The downloaded MiniSEED files can be opened and analysed independently using ObsPy.

For example:

```python
from obspy import read

stream = read(
    "data/waveforms/GE_KIBK_2012-01-01_2012-01-02.mseed"
)

print(stream)
stream.plot()
```

This provides a starting point for further seismic analysis and processing.

Researchers can develop their own workflows for filtering, instrument response correction, event picking, signal analysis and other seismological applications.

## Availability Checks and Limitations

The downloader performs an archive availability check before attempting waveform retrieval.

Availability information is advisory. An absence of records in the availability response does not necessarily mean waveform data cannot be retrieved. The downloader can still attempt the waveform request.

To bypass the availability check:

```bash
python scripts/download_waveforms.py \
    --network GE \
    --station KIBK \
    --start 2012-01-01 \
    --end 2012-01-02 \
    --skip-availability
```

Successful waveform retrieval depends on the availability of data for the requested network, station, channel and time interval, as well as access to the selected FDSN provider.

## Data Format

Waveforms are retrieved in MiniSEED format, a standard format for seismological time-series data. ObsPy provides the tools used in this project to read and handle these files.

## Acknowledgements

Waveform data are retrieved through the [GEOFON Data Centre](https://geofon.gfz.de/) and its FDSN web services.

Users should consult the data provider's terms and conditions when using retrieved waveform data in research and publications.
