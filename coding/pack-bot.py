"""Pack a suitcase from two JSON endpoints (suitcase + inventory).

Items are taken greedily by value density (value/volume). That is
optimal for the fractional knapsack, but only a heuristic for the
0/1 knapsack, where exact solutions need DP over capacity.
Fixes vs the original: items that do not fit are skipped instead of
stopping the packing, an exact fit is accepted, and the reported
"value" is the total value (the original summed volumes).
Usage: pack-bot.py <suitcase_url> <inventory_url>
"""

import json
import sys

import requests


def get_suitcase_size(suitcase_url):
    response = requests.get(suitcase_url, timeout=30)
    response.raise_for_status()
    return response.json()["volume"]


def get_density_sorted(inventory_url):
    response = requests.get(inventory_url, timeout=30)
    response.raise_for_status()
    inventory = response.json()
    for part in inventory:
        part["density"] = float(part["value"]) / float(part["volume"])
    return sorted(inventory, key=lambda part: part["density"], reverse=True)


def pack(suitcase_volume, parts):
    """Greedily choose parts by density; return (ids, total_value)."""
    remaining = suitcase_volume
    id_list = []
    total_value = 0
    for part in parts:
        if part["volume"] <= remaining:
            remaining -= part["volume"]
            id_list.append(part["id"])
            total_value += part["value"]
    return id_list, total_value


def get_most_valuable_set(suitcase_url, inventory_url):
    volume = get_suitcase_size(suitcase_url)
    parts = get_density_sorted(inventory_url)
    id_list, total_value = pack(volume, parts)
    result = {"part_ids": id_list, "value": total_value}
    return json.dumps(result, sort_keys=True, indent=4, separators=(",", ":"))


def main(argv):
    if len(argv) != 3:
        raise SystemExit("Usage: pack-bot.py <suitcase_url> <inventory_url>")
    print(get_most_valuable_set(argv[1], argv[2]))


if __name__ == "__main__":
    main(sys.argv)
