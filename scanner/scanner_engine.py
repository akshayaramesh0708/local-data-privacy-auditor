
from detectors.secret_detector import detect_secrets
from detectors.privacy_detector import detect_personal_data


def scan_text(text, filename="Unknown"):

    # Run secret detection
    secret_results = detect_secrets(text, filename)

    # Run personal data detection
    privacy_results = detect_personal_data(text, filename)

    # Combine both results
    all_findings = secret_results + privacy_results

    # Count findings by severity
    high = sum(1 for r in all_findings if r["severity"] == "High")
    medium = sum(1 for r in all_findings if r["severity"] == "Medium")
    low = sum(1 for r in all_findings if r["severity"] == "Low")

    # Create summary
    summary = {
        "filename": filename,
        "total_findings": len(all_findings),
        "high": high,
        "medium": medium,
        "low": low
    }

    return {
        "summary": summary,
        "findings": all_findings
    }
