#!/usr/bin/env python3
"""Inspect storage and list the maps saved on the Aurora device."""

import argparse

from _demo_common import connect_sdk, load_sdk_module

aurora = load_sdk_module()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", help="Aurora IP address (default: auto-discovery)")
    args = parser.parse_args()

    with aurora.AuroraSDK() as sdk:
        connect_sdk(sdk, args.device)
        info = sdk.data_provider.get_last_device_basic_info()
        if not info.isSupportPersistenceMap():
            print("Device map storage is not supported")
            return

        storage = sdk.persistence_map.get_status()
        print("Storage state:", storage.working_state)
        print("Free bytes:", storage.storage_free_bytes)
        if storage.working_state != aurora.PERSISTENCE_MAP_STATE_READY:
            print("Storage is not ready")
            return

        maps = sdk.persistence_map.get_map_list()
        print("Stored maps:", len(maps))
        for entry in maps:
            print(entry.filename.decode("utf-8", errors="replace"), entry.size_bytes, "bytes")


if __name__ == "__main__":
    main()
