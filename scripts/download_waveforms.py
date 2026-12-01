
#!/usr/bin/env python3

import argparse
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

from obspy import UTCDateTime
from obspy.clients.fdsn import Client
from obspy.clients.fdsn.header import FDSNNoDataException


def check_availability(args, starttime, endtime):
    """Check whether waveform records exist in the provider's archive."""

    endpoint = (
        args.provider.rstrip("/")
        + "/fdsnws/availability/1/query"
    )

    params = {
        "format": "text",
        "net": args.network,
        "sta": args.station,
        "loc": args.location,
        "cha": args.channel,
        "start": str(starttime),
        "end": str(endtime),
    }

    url = endpoint + "?" + urlencode(params)

    print("Checking waveform availability...")

    try:
        with urlopen(url, timeout=60) as response:
            content = response.read().decode("utf-8")

    except HTTPError as error:
        raise RuntimeError(
            f"Availability service returned HTTP {error.code}."
        )

    except URLError as error:
        raise RuntimeError(
            f"Could not connect to availability service: {error.reason}"
        )

    records = [
        line for line in content.splitlines()
        if line.strip() and not line.startswith("#")
    ]

    if not records:
        print("No archived waveform records found.")
        return False

    print(f"Availability records found: {len(records)}")

    for record in records:
        print(" ", record)

    return True


def download_waveforms(args):
    starttime = UTCDateTime(args.start)
    endtime = UTCDateTime(args.end)

    if endtime <= starttime:
        raise ValueError("End date must be later than start date.")

    print("\nConnecting to:", args.provider)
    print(f"Network: {args.network}")
    print(f"Station: {args.station}")
    print(f"Time range: {starttime} to {endtime}")

    if not args.skip_availability:
        available = check_availability(args, starttime, endtime)

        if not available:
            print(
                "Warning: Availability records were not found. "
                "Attempting waveform download anyway."
            )


    print("\nRequesting waveform data...\n")

    client = Client(args.provider)

    try:
        stream = client.get_waveforms(
            network=args.network,
            station=args.station,
            location=args.location,
            channel=args.channel,
            starttime=starttime,
            endtime=endtime
        )

        if len(stream) == 0:
            print("No waveform data returned.")
            return

        output_dir = Path(args.output)
        output_dir.mkdir(parents=True, exist_ok=True)

        filename = (
            f"{args.network}_{args.station}_"
            f"{args.start}_{args.end}.mseed"
        )

        output_path = output_dir / filename
        stream.write(str(output_path), format="MSEED")

        print("\nDownload successful.")
        print(f"Traces retrieved: {len(stream)}")
        print(f"Saved to: {output_path}")

    except FDSNNoDataException:
        print("No waveform data available for this request.")

    except Exception as error:
        message = str(error)

        if "403" in message or "Forbidden" in message:
            print("Access denied (HTTP 403).")
            print("The provider may restrict access to these data.")
        else:
            print(f"Download failed: {message}")


def main():
    parser = argparse.ArgumentParser(
        description="Download seismic waveforms from an FDSN service."
    )

    parser.add_argument(
        "--network", required=True,
        help="Seismic network code, e.g. GE"
    )

    parser.add_argument(
        "--station", required=True,
        help="Station code, e.g. KIBK"
    )

    parser.add_argument(
        "--start", required=True,
        help="Start date in YYYY-MM-DD format"
    )

    parser.add_argument(
        "--end", required=True,
        help="End date in YYYY-MM-DD format (exclusive)"
    )

    parser.add_argument(
        "--location", default="*",
        help="Location code (default: *)"
    )

    parser.add_argument(
        "--channel", default="BH*",
        help="Channel code (default: BH*)"
    )

    parser.add_argument(
        "--provider", default="https://geofon.gfz.de",
        help="FDSN data provider"
    )

    parser.add_argument(
        "--output", default="data/waveforms",
        help="Output directory"
    )

    parser.add_argument(
        "--skip-availability",
        action="store_true",
        help="Skip the archive availability check"
    )

    args = parser.parse_args()
    download_waveforms(args)


if __name__ == "__main__":
    main()

