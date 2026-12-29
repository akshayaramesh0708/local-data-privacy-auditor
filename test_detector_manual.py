
from detectors.privacy_detector import detect_personal_data

sample_text = """
Email: student@example.com
Mobile: 9876543210
Contact: +91 8765432109
"""

results = detect_personal_data(sample_text, "privacy_sample.txt")

for result in results:
    print(result)
