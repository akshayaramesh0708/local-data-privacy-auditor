
from detectors.privacy_detector import detect_personal_data

sample_text = """
Email: student@example.com
Mobile: 9876543210
Contact: +91 8765432109
"""

results = detect_personal_data(
    sample_text,
    "privacy_sample.txt"
)

print("PRIVACY DETECTION RESULTS")

for result in results:
    print(result)

print("Total findings:", len(results))
