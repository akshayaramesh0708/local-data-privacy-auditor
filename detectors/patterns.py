
import re

SECRET_PATTERNS = [
    {
        "type": "API Key",
        "pattern": re.compile(
            r"\b(?:api[_-]?key|secret[_-]?key)\b"
            r"\s*[:=]\s*['\"]?"
            r"(?P<value>[A-Za-z0-9_-]{8,})",
            re.IGNORECASE
        ),
        "severity": "High",
        "recommendation": "Store API keys in environment variables."
    },
    {
        "type": "Database Connection String",
        "pattern": re.compile(
            r"\b(?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|redis)://"
            r"(?P<value>[^@\s/'\"]+:[^@\s/'\"]+)@",
            re.IGNORECASE
        ),
        "severity": "High",
        "recommendation": "Remove exposed database credentials and store them securely in environment variables."
    },
    {
        "type": "Hard-coded Password",
        "pattern": re.compile(
            r"\b(?:password|passwd|pwd)\b"
            r"\s*[:=]\s*['\"]?"
            r"(?P<value>[^'\"\s,;]{4,})",
            re.IGNORECASE
        ),
        "severity": "High",
        "recommendation": "Remove hard-coded passwords."
    },
    {
        "type": "Access Token",
        "pattern": re.compile(
            r"\b(?:access_token|auth_token)\b"
            r"\s*[:=]\s*['\"]?"
            r"(?P<value>[A-Za-z0-9_.-]{8,})",
            re.IGNORECASE
        ),
        "severity": "High",
        "recommendation": "Store tokens securely and rotate exposed tokens."
    },
    {
        "type": "Private Key Marker",
        "pattern": re.compile(
            r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
            re.IGNORECASE
        ),
        "severity": "High",
        "recommendation": "Remove private keys from shared files."
    }
]
