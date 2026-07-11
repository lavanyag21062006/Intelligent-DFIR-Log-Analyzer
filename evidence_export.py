import csv
import os

def export_evidence(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count,
    score,
    level
):

    os.makedirs("output", exist_ok=True)

    with open(
        "output/evidence_report.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(["Evidence Type", "Value"])

        writer.writerow(["Failed Logins", failed_logins])
        writer.writerow(["Browser Entries", browser_visits])
        writer.writerow(["Suspicious URLs", suspicious_count])
        writer.writerow(["Risk Score", score])
        writer.writerow(["IOC Detections", ioc_count])
        writer.writerow(["Risk Level", level])

    print("\nEvidence CSV Exported Successfully!")