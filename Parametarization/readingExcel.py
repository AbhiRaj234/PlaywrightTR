from pathlib import Path

from openpyxl import load_workbook


PROJECT_ROOT = Path(__file__).resolve().parents[1]
EXCEL_FILE = PROJECT_ROOT / "testData" / "testcasesLogin.xlsx"


def read_excel_data(file_path=EXCEL_FILE, sheet_name=None):
    """Return worksheet rows as dictionaries keyed by the header row."""
    workbook = load_workbook(file_path, read_only=True, data_only=True)
    try:
        worksheet = workbook[sheet_name] if sheet_name else workbook.active
        rows = worksheet.iter_rows(values_only=True)
        headers = next(rows, None)

        if not headers:
            raise ValueError(f"Worksheet '{worksheet.title}' is empty.")

        headers = [str(header).strip() if header is not None else "" for header in headers]
        if any(not header for header in headers):
            raise ValueError(f"Worksheet '{worksheet.title}' has an empty column header.")
        if len(headers) != len(set(headers)):
            raise ValueError(f"Worksheet '{worksheet.title}' has duplicate column headers.")

        records = []
        for row in rows:
            if not any(value is not None for value in row):
                continue
            records.append(dict(zip(headers, row)))

        return records
    finally:
        workbook.close()


if __name__ == "__main__":
    for record in read_excel_data():
        print(record)