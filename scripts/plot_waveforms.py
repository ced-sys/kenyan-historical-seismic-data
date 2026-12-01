from pathlib import Path
from obspy import read
import matplotlib.pyplot as plt

DATA_DIR = Path("data/waveforms")
OUTPUT_DIR = Path("waveform_plots")

OUTPUT_DIR.mkdir(exist_ok=True)

files = sorted(DATA_DIR.glob("*.mseed"))

if not files:
    print("No MiniSEED files found.")
    raise SystemExit

for file in files:

    print(f"\nReading: {file.name}")

    st = read(str(file))

    print(st)

    if len(st) == 0:
        print("No traces found.")
        continue

    fig = st.plot(
        type="relative",
        equal_scale=False,
        size=(1600, 1000),
        outfile=str(OUTPUT_DIR / f"{file.stem}.png")
    )

    print(f"Saved: {OUTPUT_DIR / (file.stem + '.png')}")

print("\nAll waveform plots generated.")
