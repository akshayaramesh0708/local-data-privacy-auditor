
from scanner.scanner_engine import scan_text

sample_text = """
API_KEY = "dummy123456789"
password = "demoPassword123"
access_token = "sampletoken12345"

Email: student@example.com
Mobile: 9876543210
Contact: +91 8765432109
"""

result = scan_text(sample_text, "combined_sample.txt")

print("\n========== UNIFIED SCAN REPORT ==========")

print("\nSCAN SUMMARY")

for key, value in result["summary"].items():
    print(f"{key}: {value}")

print("\nDETECTED FINDINGS")

for finding in result["findings"]:
    print(finding)

print("\n========== SCAN COMPLETED ==========")
