import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

FILE_PATH = "reports/TestReport.xlsx"

HEADERS = [
    "TC_ID","Module","Title","Steps","Expected",
    "Actual","Status","Screenshot"
]

def init_report():
    os.makedirs("reports", exist_ok=True)

    if not os.path.exists(FILE_PATH):
        wb = Workbook()
        ws = wb.active
        ws.title = "Results"
        ws.append(HEADERS)

        for cell in ws[1]:
            cell.font = Font(bold=True)

        wb.save(FILE_PATH)

def write_result(tc_id, module, title, steps, expected, actual, status, screenshot=""):
    init_report()
    wb = load_workbook(FILE_PATH)
    ws = wb["Results"]

    ws.append([tc_id, module, title, steps, expected, actual, status, screenshot])
    wb.save(FILE_PATH)
