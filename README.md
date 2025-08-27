# Offline WiFi Intrusion Analyzer (Demo)

## What it does
- Parse saved packet logs (CSV) or optionally PCAP.
- Detect suspicious devices and basic attack patterns.
- Produce JSON report in `reports/report.json`.

## Quick start
1. Create venv and install deps:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   # source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Put your CSV log in `logs/` or a pcap file.
3. Run:
   ```bash
   python app.py
   ```
## Notes
- CSV format expected: columns `timestamp,src,dst,proto,len,info` (sample provided).
- PCAP parsing requires `scapy` and may need admin rights for some operations.
- This is an educational tool — extend for production use.
