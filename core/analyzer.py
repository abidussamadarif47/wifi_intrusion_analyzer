import json
import os
from collections import Counter

def analyze_log(records):
    report = {
        "total_packets": len(records),
        "unique_sources": len(set(r.get("src") for r in records if r.get("src"))),
        "unique_destinations": len(set(r.get("dst") for r in records if r.get("dst"))),
        "suspicious_devices": [],
        "possible_attacks": []
    }

    # Suspicious devices detection
    src_counter = Counter(r.get("src") for r in records if r.get("src"))
    for src, count in src_counter.items():
        if count > (0.3 * len(records)):
            report["suspicious_devices"].append(src)

    if report["total_packets"] > 1000:
        report["possible_attacks"].append("High traffic volume (Possible DoS)")

    # --- Fix for reports folder ---
    # Use __file__ to get current directory of analyzer.py
    current_dir = os.path.dirname(os.path.abspath(__file__))
    reports_dir = os.path.join(current_dir, "..", "reports")  # parent folder /reports
    os.makedirs(reports_dir, exist_ok=True)

    report_path = os.path.join(reports_dir, "report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    print(f"\n[INFO] Report saved to '{report_path}'")
    return report
