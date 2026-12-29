
from io import BytesIO

from scanner.file_reader import read_uploaded_file


# Create a fictional sample file
sample_content = """
API_KEY = "dummy123456789"
password = "demoPassword123"

Email: student@example.com
Mobile: 9876543210
"""

# Simulate an uploaded file
sample_file = BytesIO(sample_content.encode("utf-8"))

# Give the simulated file a name
sample_file.name = "sample.txt"

# Read the file
result = read_uploaded_file(sample_file)

print("\n========== FILE READER TEST ==========")

print("Filename:", result["filename"])
print("Extension:", result["extension"])
print("File Size:", result["size"], "bytes")

print("\nEXTRACTED CONTENT:")
print(result["text"])

print("\n========== TEST COMPLETED ==========")
