import PyPDF2

with open("resources/cheat_sheet.pdf", "rb") as file:
    reader = PyPDF2.PdfReader(file)
    print(len(reader.pages))
