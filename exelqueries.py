import uuid
import os
import register
from openpyxl import Workbook, load_workbook
from datetime import datetime
from docx import Document

# узнаем текущий путь
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Папка и файл для хранения данных
DATA_DIR = os.path.join(SCRIPT_DIR, "data")
DUMPS_DIR = os.path.join(SCRIPT_DIR, "dumps")
EXCEL_FILE = os.path.join(DATA_DIR, "Users.xlsx")

# Создаем Excel-файл, если он не существует
def create_exel() -> None:
    
    os.makedirs(DATA_DIR, exist_ok=True)

    wb = Workbook()
    ws = wb.active
    ws.title = "Users"
                
    headers = [
        "ID", "Ник", "Номер телефона", "Email", "Пароль", 
        "Номер банковской карты", "Срок действия карты", "Дата регистрации"
    ]

    ws.append(headers)
    wb.save(EXCEL_FILE)

# генерируем следующий id
def create_id() -> str:
    
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    
    existing_ids = set()
    for row in range(2, ws.max_row + 1):
        existing_id = ws.cell(row=row, column=1).value
        if existing_id:
            existing_ids.add(str(existing_id))
    
    while True:
        new_id = str(uuid.uuid4())
        if new_id not in existing_ids:
            return new_id

# добавляем юзера в exel
def add_user_to_excel():

    if not os.path.exists(EXCEL_FILE):
        create_exel()

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    
    # собираем данные в множество
    user_data = {
                    "username" : register.username(), 
                    "email" : register.email(), 
                    "phone" : register.phone(),
                    "password" : str,
                    "payment": dict,
                    "registration date" : datetime.now() 
                }

    user_data["password"] = register.password(user_data["username"], user_data["email"])
    user_data["payment"] = register.payment()

    row = [
        create_id(),
        user_data["username"],
        user_data["phone"],
        user_data["email"],
        user_data["password"],
        user_data["payment"]["card"],
        str(user_data["payment"]["card_expiry"]),
        str(user_data["registration date"])
    ]
    
    ws.append(row)
    wb.save(EXCEL_FILE)

# выводим пользователей
def print_users():

    if not os.path.exists(EXCEL_FILE):
        print("Файл с пользователями не найден!")
        return
    
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    
    if ws.max_row <= 1:
        print("Нет зарегистрированных пользователей")
        return
    
    print(f"{" " * 15} ID {" " * 33} Ник")
    print("-"*67)
    
    for row in range(2, ws.max_row + 1):
        user_id = ws.cell(row=row, column=1).value
        username = ws.cell(row=row, column=2).value
        print(f"{str(user_id)}{" " * 5}|{" " * 5}{str(username)}")

    print("-"*67)

# удаляем по uuid
def delete_user_by_uuid(target_uuid: str) -> bool:

    if not os.path.exists(EXCEL_FILE):
        return False
        
    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
        
    row_to_delete = None
    for row in range(2, ws.max_row + 1):
        cell_value = ws.cell(row=row, column=1).value
        if cell_value == target_uuid:
            row_to_delete = row
            break

    if not (row_to_delete):
        return False
        
    ws.delete_rows(row_to_delete)
    wb.save(EXCEL_FILE)
    return True

# cоздаем doсx файл
def create_user_document(target_uuid: str) -> bool:
    if not os.path.exists(EXCEL_FILE):
        return False

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
        
    user_data = {}
    for row in range(2, ws.max_row + 1):
        cell_value = ws.cell(row=row, column=1).value
        if cell_value == target_uuid:

            user_data = {
                "id": ws.cell(row=row, column=1).value,  # ID
                "username": ws.cell(row=row, column=2).value,  # Ник
                "phone": ws.cell(row=row, column=3).value,  # Телефон
                "email": ws.cell(row=row, column=4).value,  # Email
                "password": ws.cell(row=row, column=5).value,  # Пароль
                "card_number": ws.cell(row=row, column=6).value,  # Карта
                "card_expiry": ws.cell(row=row, column=7).value,  # Срок карты
                "registration_date": ws.cell(row=row, column=8).value  # Дата регистрации
            }
            break
    
    if not user_data:
        print(f"Пользователь с UUID {target_uuid} не найден")
        return False
    
    dump_dir = os.path.join(DUMPS_DIR, target_uuid)
    os.makedirs(dump_dir, exist_ok=True)
    
    docx_path = os.path.join(dump_dir, f"{target_uuid}.docx")

    doc = Document()
    
    doc.add_heading('Данные пользователя', level=1)
    doc.add_paragraph(f'Дата создания: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    doc.add_paragraph(f'UUID документа: {target_uuid}')
    doc.add_paragraph()
    
    fields = [
        ("ID", user_data["id"]),
        ("Никнейм", user_data["username"]),
        ("Номер телефона", user_data["phone"]),
        ("Email", user_data["email"]),
        ("Пароль", "***" + user_data["password"][-3:] if user_data["password"] else "Не указано"),
        ("Номер банковской карты", user_data["card_number"]),
        ("Срок действия карты", user_data["card_expiry"]),
        ("Дата регистрации", user_data["registration_date"])
    ]
    
    table = doc.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Поле'
    hdr_cells[1].text = 'Значение'
    
    for field_name, field_value in fields:
        row_cells = table.add_row().cells
        row_cells[0].text = str(field_name)
        row_cells[1].text = str(field_value)
    
    doc.save(docx_path)
    return True

# получаем потзователя по ID
def get_user_by_uuid(target_uuid: str) -> dict:
    if not os.path.exists(EXCEL_FILE):
        return None

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
        
    for row in range(2, ws.max_row + 1):
        if ws.cell(row=row, column=1).value == target_uuid:
            return {
                "id": ws.cell(row=row, column=1).value,
                "username": ws.cell(row=row, column=2).value,
                "phone": ws.cell(row=row, column=3).value,
                "email": ws.cell(row=row, column=4).value,
                "password": ws.cell(row=row, column=5).value,
                "card_number": ws.cell(row=row, column=6).value,
                "card_expiry": ws.cell(row=row, column=7).value,
                "registration_date": ws.cell(row=row, column=8).value
            }
    return None

# выгружаем *.json
def export_user_json(target_uuid: str) -> bool:
    import json  # Добавить в начало файла
    
    user_data = get_user_by_uuid(target_uuid)
    if not user_data:
        print(f"Пользователь с UUID {target_uuid} не найден")
        return False
    
    dump_dir = os.path.join(DUMPS_DIR, target_uuid)
    os.makedirs(dump_dir, exist_ok=True)
    json_path = os.path.join(dump_dir, f"{target_uuid}.json")
    
    json_data = {
        "uuid": user_data["id"],
        "profile": {
            "username": user_data["username"],
            "phone": user_data["phone"],
            "email": user_data["email"]
        },
        "payment": {
            "card_mask": f"{user_data['card_number'][:6]}******{user_data['card_number'][-4:]}" if user_data['card_number'] else "",
            "card_expiry": user_data["card_expiry"]
        },
        "meta": {
            "registration_date": user_data["registration_date"]
        }
    }
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)