from openpyxl import load_workbook

def get_customer_data(path, sheet_name):
    wb = load_workbook(path)
    sheet = wb[sheet_name]

    data = []
    headers = [cell.value for cell in sheet[1]]

    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append(dict(zip(headers, row)))

    return data
