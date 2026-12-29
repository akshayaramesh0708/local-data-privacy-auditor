# Local Data Privacy & Secret Exposure Auditor

## Overview

Local Data Privacy & Secret Exposure Auditor is a Python-based security application designed to identify exposed secrets and sensitive personal information in uploaded text-based files.

The application scans files, detects potential security risks, masks sensitive values and presents the results through an interactive dashboard. It also generates downloadable PDF reports.

## Objectives

- Identify exposed API keys, passwords, access tokens and database credentials.
- Detect personal information such as email addresses and Indian mobile numbers.
- Mask detected sensitive values to reduce unnecessary exposure.
- Classify findings according to severity.
- Provide an interactive dashboard for analysing scan results.
- Generate PDF reports for documentation and review.

## Key Features

- **Secret Detection:** Identifies API keys, hard-coded passwords, access tokens, private key markers and database connection credentials.
- **Personal Data Detection:** Detects email addresses and Indian mobile numbers.
- **Sensitive Data Masking:** Masks detected values in the results.
- **Multiple File Scanning:** Allows users to upload and scan multiple files.
- **Interactive Dashboard:** Displays security findings using charts and summary metrics.
- **Filtering and Search:** Helps users filter findings by severity and search for specific results.
- **PDF Report Generation:** Generates downloadable reports containing scan summaries and findings.
- **File Validation:** Supports selected text-based formats and enforces a 2 MB size limit per file.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- ReportLab
- Regular Expressions (Regex)

## Supported File Formats

TXT, PY, JSON, CSV, MD, LOG, HTML, XML, YAML, YML, INI and ENV.

## Project Structure

```text
Local data identifier/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── detectors/
│   ├── secret_detector.py
│   ├── privacy_detector.py
│   └── patterns.py
│
├── scanner/
│   ├── file_reader.py
│   └── scanner_engine.py
│
└── venv/
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/akshayaramesh0708/local-data-privacy-auditor.git
```

### 2. Navigate to the project folder

```bash
cd "Local data identifier"
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## How It Works

1. Upload one or more supported files.
2. Start the scanning process.
3. The application reads and validates the uploaded files.
4. Detection modules scan the file contents for potential secrets and personal information.
5. Detected values are masked and categorised by severity.
6. The dashboard displays the findings and summary.
7. Download the results as a PDF report.

## Project Outcome

The application provides a simple way to identify potential secret exposures and personal data in text-based files. It helps users review security findings and understand where sensitive information may be exposed.

## Disclaimer

This project is intended for educational and demonstration purposes. Detection is pattern-based and may produce false positives or miss some sensitive information. It is not a replacement for a comprehensive security audit.

---

**Developed as a Python-based data privacy and security project.**
# local-data-privacy-auditor
A Python-based security tool that detects exposed secrets and personal information in files, masks sensitive values, and generates interactive security reports.
