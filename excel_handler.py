import openpyxl
from openpyxl.utils import get_column_letter
from pprint import pprint

# wb = openpyxl.workbook()
wb = openpyxl.load_workbook("resources/transactions.xlsx")
print(wb.sheetnames)  # ['Sheet1']

# wb.create_sheet("Sheet2", 0)
# wb.remove(sheet)

sheet = wb["Sheet1"]
sheet.append([1, 2, 3])
# sheet.insert_rows()
# sheet.insert_cols()
# sheet.delete_rows()
# sheet.delete_cols()

columns = sheet["A"]
print(columns)

# specific_cells = sheet["A:C"]
# specific_cells = sheet[1:3]
specific_cells = sheet["A1:C3"]
pprint(specific_cells, width=1)

# cell = sheet["A1"]
cell = sheet.cell(row=1, column=1)
print(cell.value)                       # transaction_id
print(cell.row)                         # 1
print(cell.column)                      # 1
print(get_column_letter(cell.column))   # A
print(cell.coordinate)                  # A1

print(sheet.max_row)
print(sheet.max_column)

for row in range(1, sheet.max_row + 1):
    for column in range(1, sheet.max_column + 1):
        cell = sheet.cell(row, column)
        print(cell.value)

# wb.save("resources/transactions2.xlsx")
