from modules.event_logs import detect_failed_logins
from modules.browser_history import analyze_browser_history
from modules.risk_score import calculate_risk
from modules.report_generator import generate_report
from modules.evidence_export import export_evidence

print("DFIR Log Analyzer Started\n")

failed_logins = detect_failed_logins()

browser_visits, suspicious_count, ioc_count = analyze_browser_history()
score, level = calculate_risk(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count
)


print("\n===== RISK ASSESSMENT =====")
print("Risk Score:", score)
print("Risk Level:", level)

generate_report(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count,
    score,
    level
)
export_evidence(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count,
    score,
    level
)