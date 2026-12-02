#!/usr/bin/env python3
"""
inspect_mseed.py - first look at a downloaded miniSEED file.

Usage:
    python inspect_mseed.py path/to/file.mseed
    python inspect_mseed.py path/to/file.mseed --fmin 1 --fmax 20
"""

import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # no display needed; we save a PNG
import matplotlib.pyplot as plt
import numpy as np
from obspy import read

TARGET_RATE_HZ = 100.0  # PhaseNet's expected sampling rate


def describe_traces(stream):
    print("\n=== TRACES ===")
    for i, tr in enumerate(stream):
        s = tr.stats
        print(
            f"[{i}] {tr.id:<18} "
            f"rate={s.sampling_rate:g} Hz  npts={s.npts}  "
            f"{s.starttime} -> {s.endtime}  "
            f"({s.endtime - s.starttime:.1f} s)"
        )

    ids = sorted({tr.id for tr in stream})
    comps = sorted({tr.stats.channel[-1] for tr in stream})
    print(f"\nUnique channel IDs : {len(ids)}")
    print(f"Components present : {', '.join(comps)}")


def check_sampling_rate(stream):
    print("\n=== SAMPLING RATE CHECK ===")
    rates = sorted({tr.stats.sampling_rate for tr in stream})
    print(f"Sampling rates found: {rates}")
    for r in rates:
        if r == TARGET_RATE_HZ:
            print(f"  {r:g} Hz -> matches PhaseNet's {TARGET_RATE_HZ:g} Hz.")
        else:
            print(
                f"  {r:g} Hz -> differs from {TARGET_RATE_HZ:g} Hz. "
                "We will need to resample (or adapt the model)."
            )


def check_gaps(stream):
    print("\n=== GAPS / OVERLAPS ===")
    gaps = stream.get_gaps()
    if not gaps:
        print("None found.")
        return
    for g in gaps:
        net, sta, loc, cha, t1, t2, delta, nsamples = g
        kind = "gap" if delta > 0 else "overlap"
        print(f"{net}.{sta}.{loc}.{cha}: {kind} of {abs(delta):.2f} s "
              f"between {t1} and {t2}")


def amplitude_stats(stream):
    print("\n=== AMPLITUDE STATS (raw counts) ===")
    for tr in stream:
        data = np.ma.filled(tr.data.astype(float), np.nan)
        mean = np.nanmean(data)
        std = np.nanstd(data)
        peak = np.nanmax(np.abs(data - mean))
        flag = ""
        if std == 0:
            flag = "  <-- FLAT TRACE (dead channel?)"
        elif np.isnan(data).any():
            flag = "  <-- contains masked/missing samples"
        print(f"{tr.id:<18} mean={mean:12.1f}  std={std:10.1f}  "
              f"max|dev|={peak:12.1f}{flag}")


def plot_stream(stream, fmin, fmax, out_png):
    """Raw (demeaned) and band-passed waveforms, one row per trace."""
    n = len(stream)
    fig, axes = plt.subplots(n, 2, figsize=(14, 2.6 * n), squeeze=False)

    for row, tr in enumerate(stream):
        raw = tr.copy()
        raw.detrend("demean")

        filt = tr.copy()
        filt.detrend("linear")
        filt.taper(max_percentage=0.05)
        nyq = filt.stats.sampling_rate / 2.0
        if fmax < nyq:
            filt.filter("bandpass", freqmin=fmin, freqmax=fmax,
                        corners=4, zerophase=True)
        else:
            print(f"Note: fmax={fmax} >= Nyquist ({nyq}) for {tr.id}; "
                  "band-pass skipped for that trace.")

        t = raw.times()
        axes[row, 0].plot(t, raw.data, lw=0.5, color="black")
        axes[row, 0].set_ylabel(tr.id, fontsize=8)
        axes[row, 1].plot(t, filt.data, lw=0.5, color="tab:blue")

    axes[0, 0].set_title("Raw (demeaned)")
    axes[0, 1].set_title(f"Band-passed {fmin}-{fmax} Hz")
    axes[-1, 0].set_xlabel("Time since start (s)")
    axes[-1, 1].set_xlabel("Time since start (s)")
    fig.tight_layout()
    fig.savefig(out_png, dpi=130)
    plt.close(fig)
    print(f"\nSaved plot -> {out_png}")


def main():
    ap = argparse.ArgumentParser(description="Inspect a miniSEED file.")
    ap.add_argument("file", help="path to a miniSEED file")
    ap.add_argument("--fmin", type=float, default=1.0,
                    help="band-pass low corner in Hz (default 1)")
    ap.add_argument("--fmax", type=float, default=20.0,
                    help="band-pass high corner in Hz (default 20)")
    args = ap.parse_args()

    path = Path(args.file)
    if not path.exists():
        sys.exit(f"File not found: {path}")

    print(f"Reading {path}  ({path.stat().st_size / 1024:.1f} KB)")
    stream = read(str(path))
    if len(stream) == 0:
        sys.exit("The file contains no traces.")

    stream.sort()
    describe_traces(stream)
    check_sampling_rate(stream)
    check_gaps(stream)
    amplitude_stats(stream)
    plot_stream(stream, args.fmin, args.fmax, path.with_suffix(".png"))


if __name__ == "__main__":
    main()
