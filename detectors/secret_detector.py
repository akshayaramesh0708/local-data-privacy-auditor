
from detectors.patterns import SECRET_PATTERNS


def mask_value(value):
    if len(value) <= 4:
        return "*" * len(value)

    return "*" * (len(value) - 4) + value[-4:]


def detect_secrets(text, filename="Unknown"):

    findings = []

    for line_number, line in enumerate(text.splitlines(), start=1):

        for rule in SECRET_PATTERNS:

            matches = rule["pattern"].finditer(line)

            for match in matches:

                value = match.groupdict().get("value")

                if value:
                    masked = mask_value(value)
                else:
                    masked = "[PRIVATE KEY MARKER]"

                findings.append({
                    "filename": filename,
                    "line": line_number,
                    "type": rule["type"],
                    "severity": rule["severity"],
                    "detected_value": masked,
                    "recommendation": rule["recommendation"]
                })

    return findings
