from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
    failed_logins,
    browser_visits,
    suspicious_count,
    ioc_count,
    score,
    level
):

    pdf = SimpleDocTemplate("reports/DFIR_Report.pdf")

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("DFIR Investigation Report", styles['Title'])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph("Investigation Summary", styles['Heading2'])
    )

    content.append(
        Paragraph(
            f"Failed Login Attempts: {failed_logins}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"Browser Entries Analysed: {browser_visits}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"Suspicious URLs Detected: {suspicious_count}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"IOC Detections: {ioc_count}",
            styles['Normal']
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph("Risk Assessment", styles['Heading2'])
    )

    content.append(
        Paragraph(
            f"Risk Score: {score}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"Risk Level: {level}",
            styles['Normal']
        )
    )

    content.append(Spacer(1, 12))

    if score == 0:
        conclusion = "No suspicious activity detected."
    else:
        conclusion = "Potential suspicious activity identified. Further investigation recommended."

    content.append(
        Paragraph("Conclusion", styles['Heading2'])
    )

    content.append(
        Paragraph(conclusion, styles['Normal'])
    )

    pdf.build(content)

    print("\nPDF Report Generated Successfully!")