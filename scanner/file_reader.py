
from pathlib import Path


# Supported file formats
SUPPORTED_EXTENSIONS = {
    ".txt",
    ".py",
    ".json",
    ".csv",
    ".md",
    ".log",
    ".html",
    ".xml",
    ".yaml",
    ".yml",
    ".ini",
    ".env"
}

MAX_FILE_SIZE = 2 * 1024 * 1024  # 2 MB


def read_uploaded_file(uploaded_file):

    """
    Reads an uploaded text-based file safely.
    Returns filename and extracted text.
    """

    filename = Path(uploaded_file.name).name
    extension = Path(filename).suffix.lower()

    # Check file extension
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    # Read file bytes
    file_bytes = uploaded_file.getvalue()

    # Check file size
    if len(file_bytes) > MAX_FILE_SIZE:
        raise ValueError("File exceeds the 2 MB size limit.")

    # Reject binary or null-byte content
    if b"\x00" in file_bytes:
        raise ValueError("Binary files are not supported.")

    # Decode file content
    try:
        text = file_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            raise ValueError(
                "Unable to read file. Please use UTF-8 encoding."
            )

    return {
        "filename": filename,
        "text": text,
        "size": len(file_bytes),
        "extension": extension
    }
