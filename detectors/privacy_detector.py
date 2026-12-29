
import re


PRIVACY_PATTERNS = [
    {
        "type": "Email Address",
        "pattern": re.compile(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
        ),
        "severity": "Medium",
        "recommendation": "Avoid exposing personal email addresses."
    },
    {
        "type": "Indian Mobile Number",
        "pattern": re.compile(
            r"(?<!\w)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\w)"
        ),
        "severity": "Medium",
        "recommendation": "Mask personal mobile numbers in shared files."
    }
]


def mask_personal_data(value, data_type):

    if data_type == "Email Address":
        username, domain = value.split("@", 1)
        return username[0] + "*" * max(3, len(username) - 1) + "@" + domain

    digits = re.sub(r"\D", "", value)

    return "*" * max(0, len(digits) - 4) + digits[-4:]


def detect_personal_data(text, filename="Unknown"):

    findings = []

    for line_number, line in enumerate(text.splitlines(), start=1):

        for rule in PRIVACY_PATTERNS:

            matches = rule["pattern"].finditer(line)

            for match in matches:

                value = match.group()

                findings.append({
                    "filename": filename,
                    "line": line_number,
                    "type": rule["type"],
                    "severity": rule["severity"],
                    "detected_value": mask_personal_data(
                        value, rule["type"]
                    ),
                    "recommendation": rule["recommendation"]
                })

    return findings
