import csv
import re
from pprint import pprint

# 1. Читаем адресную книгу
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)


def process_contacts(contacts):
    header = contacts[0]
    data = contacts[1:]
    processed_list = []
    
    # Исправляем ФИО и форматируем телефоны
    for row in data:
        full_name_string = " ".join(row[:3]).strip()
        name_parts = full_name_string.split(" ")
        
        lastname = name_parts[0] if len(name_parts) > 0 else ""
        firstname = name_parts[1] if len(name_parts) > 1 else ""
        surname = name_parts[2] if len(name_parts) > 2 else ""
        
        organization = row[3]
        position = row[4]
        email = row[6]
        
        # Форматирование телефона через регулярные выражения
        phone_raw = row[5]
        phone_pattern = re.compile(
            r"(\+7|8)?\s*\(*(\d{3})\)*[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?(доб\.)\s*(\d+)\)?)?"
        )
        phone_substitution = r"+7(\2)\3-\4-\5"
        if "доб." in phone_raw:
            phone_substitution += r" доб.\8"
            
        phone = phone_pattern.sub(phone_substitution, phone_raw)
        
        processed_list.append([lastname, firstname, surname, organization, position, phone, email])

    # Шаг 3: Объединение дубликатов
    contact_dict = {}
    for contact in processed_list:
        # Ключ для группировки
        key = (contact[0], contact[1])
        if key not in contact_dict:
            contact_dict[key] = contact
        else:
            for i in range(2, 7):
                if not contact_dict[key][i]:
                    contact_dict[key][i] = contact[i]
    
    return [header] + list(contact_dict.values())

final_contacts = process_contacts(contacts_list)

# Проверка результата
pprint(final_contacts)
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(final_contacts)
