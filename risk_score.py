def calculate_risk(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count
):

    score = 0

    if failed_logins >= 5:
        score += 40

    elif failed_logins >= 1:
        score += 20

    if browser_visits >= 100:
        score += 30

    elif browser_visits >= 50:
        score += 15

    if suspicious_count > 0:
        score += 50

    if ioc_count > 0:
        score += 30

    if score <= 30:
        level = "LOW"

    elif score <= 70:
        level = "MEDIUM"

    else:
        level = "HIGH"

    return score, level