from core.parser import parse_log
from core.analyzer import analyze_log

if __name__ == "__main__":
    log_file = "logs/sample_log.csv"   # তোমার লগ ফাইল দিন
    data = parse_log(log_file)
    report = analyze_log(data)

    print("\n--- Analysis Report ---")
    for key, val in report.items():
        print(f"{key}: {val}")
