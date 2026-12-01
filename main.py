"""Simple simulation of an automated warehouse package sorter."""

DESTINATION_TO_BIN = {
    "NORTH": "NORTH_BIN",
    "SOUTH": "SOUTH_BIN",
    "EAST": "EAST_BIN",
}

PACKAGES = [
    {"id": "PKG-001", "label": "NORTH"},
    {"id": "PKG-002", "label": "EAST"},
    {"id": "PKG-003", "label": "SOUTH"},
    {"id": "PKG-004", "label": "NORTH"},
    {"id": "PKG-005", "label": "UNKNOWN"},
    {"id": "PKG-006", "label": "EAST"},
]


def sort_packages(packages):
    """Route each package to a destination bin or to REJECT."""
    bins = {name: [] for name in DESTINATION_TO_BIN.values()}
    bins["REJECT_BIN"] = []
    results = []

    for package in packages:
        package_id = package["id"]
        label = package["label"].strip().upper()
        target_bin = DESTINATION_TO_BIN.get(label, "REJECT_BIN")
        bins[target_bin].append(package_id)

        status = "REJECTED" if target_bin == "REJECT_BIN" else "SORTED"
        results.append({
            "id": package_id,
            "label": label,
            "bin": target_bin,
            "status": status,
        })
    return bins, results


def print_report(packages, bins, results):
    known_total = sum(1 for p in packages if p["label"].strip().upper() in DESTINATION_TO_BIN)
    correct = sum(1 for r in results if r["status"] == "SORTED")
    rejected = sum(1 for r in results if r["status"] == "REJECTED")
    accuracy = (correct / known_total * 100) if known_total else 0.0

    print("SMART WAREHOUSE PACKAGE SORTING SIMULATION")
    print("-" * 48)
    for result in results:
        print(f'{result["id"]}: label={result["label"]:<7} -> '
              f'{result["bin"]:<12} [{result["status"]}]')

    print("\nBIN SUMMARY")
    for bin_name, package_ids in bins.items():
        print(f"{bin_name}: {len(package_ids)} package(s) {package_ids}")

    print("\nPERFORMANCE")
    print(f"Total packages processed : {len(packages)}")
    print(f"Correctly sorted         : {correct}")
    print(f"Rejected for inspection  : {rejected}")
    print(f"Sorting accuracy         : {accuracy:.2f}%")


if __name__ == "__main__":
    bin_contents, sort_results = sort_packages(PACKAGES)
    print_report(PACKAGES, bin_contents, sort_results)
