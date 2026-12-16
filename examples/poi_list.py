#!/usr/bin/env python3
"""List points of interest (POIs) in the active Aurora map."""

import argparse

from _demo_common import connect_sdk, load_sdk_module

aurora = load_sdk_module()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", help="Aurora IP address (default: auto-discovery)")
    args = parser.parse_args()

    with aurora.AuroraSDK() as sdk:
        connect_sdk(sdk, args.device)
        try:
            points = sdk.poi.get_list()
        except (aurora.NotSupportedError, aurora.DataNotReadyError) as exc:
            print("POI list unavailable:", exc)
            return

        print("Active map POIs:", len(points))
        for point in points:
            name = point.name.decode("utf-8", errors="replace")
            print("ID:", point.poi_id, "name:", name, "map:", point.map_id)


if __name__ == "__main__":
    main()
