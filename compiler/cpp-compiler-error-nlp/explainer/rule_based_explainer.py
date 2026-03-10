import csv
import os

# Get project root directory
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Path to the labeled CSV dataset
ERROR_DIR = os.path.join(BASE_DIR, "data", "compiler_errors")
CSV_PATH = None

# Dynamically find the CSV file (Windows-safe)
for file in os.listdir(ERROR_DIR):
    if file.lower().endswith(".csv"):
        CSV_PATH = os.path.join(ERROR_DIR, file)
        break

def explain_error(error_msg):
    """
    Takes a compiler error message as input and
    returns a human-readable explanation using
    keyword-based matching.
    """

    if CSV_PATH is None:
        return "Error dataset not found."

    error_msg_lower = error_msg.lower()

    with open(CSV_PATH, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            csv_error = row["error_message"].lower()
            keywords = csv_error.split()

            # Count how many keywords match
            score = sum(1 for k in keywords if k in error_msg_lower)

            # Threshold for match
            if score >= 2:
                return row["explanation"]

    # Fallback if no match is found
    return "This is a compiler error related to invalid syntax or token formation."
