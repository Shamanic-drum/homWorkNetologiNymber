from pprint import pprint
import csv
import re
# читаем адресную книгу 

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=',')
    contacts_list = list(rows)

# обработка ФИО
contacts_processed = []
for contact in contacts_list:
    full_name_parts = " ".join(contact[:3]).split()

    lastname = full_name_parts[0] if len(full_name_parts) > 0 else ""
    firstname = full_name_parts[1] if len(full_name_parts) > 1 else ""
    surname = full_name_parts[2] if len(full_name_parts) > 2 else ""

    rest_fields = contact[3:]
    new_contact = [lastname, firstname, surname] + rest_fields
    contacts_processed.append(new_contact)

    # ПОЛУЧАЕМ номера телефонов 

phone_pattern = r'(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(?:доб\.|доб|ext\.)?\s*(\d+)\)?)?'
phone_substitution = r'+7(\2)\3-\4-\5'
phone_substitution_ext = r'+7(\2)\3-\4-\5 доб.\6'

for contact in contacts_processed:
    if contact[5]:
        phone = contact[5]
        match = re.search(phone_pattern, phone)
        if match:
            if match.group(6):
                formatted_phone = re.sub(phone_pattern, phone_substitution_ext, phone)
            
            else:
                formatted_phone = re.sub(phone_pattern, phone_substitution, phone)
            contact[5] = formatted_phone

#   обединение дублей 

contact_dict = {}
for contact in contacts_processed[1:]:
    key = (contact[0].lower(), contact[1].lower(), contact[2].lower())

    if key not in contact_dict:
        contact_dict[key] = contact
    else:
        existing = contact_dict[key]
        for i in range(len(contact)):
            if contact[i] and not existing[i]:
                existing[i] = contact[i]
        contact_dict[key] = existing

contacts_list_cleaned = [contacts_processed[0]] + list(contact_dict.values())

# форматируем вывод и удоляем пустые строки
filtered_contacts = [contacts_list_cleaned[0]]   #попытка 1 неудачная пустая строка в конце списка по прежнему появляется
for contact in contacts_list_cleaned[1:]:
    if any(contact):
        filtered_contacts.append(contact)
contacts_list_cleaned = filtered_contacts

print("=" * 80)
print("РЕЗУДЛЬТАТ ОБРАБОТКИ АДРЕСНОЙ КНИГИ")
print("=" * 80)
print(f"\n ЗАГОЛОВОК")
print(f"Фамилия: {contacts_list_cleaned[0][0]}")
print(f"Имя: {contacts_list_cleaned[0][1]}")
print(f"Очество: {contacts_list_cleaned[0][2]}")
print(f"Организация: {contacts_list_cleaned[0][3]}")
print(f"Должность: {contacts_list_cleaned[0][4]}")
print(f"Телефон: {contacts_list_cleaned[0][5]}")
print(f"Email: {contacts_list_cleaned[0][6]}")

for i, contact in enumerate(contacts_list_cleaned[1:], start = 1):
    print(f"\n ЗАПИСЬ {i}:")
    print(f"  Фамилия: {contact[0]}")
    print(f"  Имя: {contact[1]}")
    print(f"  Отчество: {contact[2]}")
    print(f"  Организация: {contact[3]}")
    print(f"  Должность: {contact[4] if contact[4] else 'не указана'}")
    print(f"  Телефон: {contact[5] if contact[5] else 'не указана'}")
    print(f"  Email: {contact[6] if contact[6] else 'не указана'}")

print("=" * 80)
print("Результат сохранен в файл phonebook.csv")
print("=" * 80 )

# сохроняем в файл phonebook
contacts_list_cleaned = [c for c in contacts_list_cleaned if any(c)] ##попытка 2 тоже не исправила ситуацию пустая строка так же появляется я уже не знаю что именно влияет на это в интернентах пишут на особенности и windows и того и сяго честно говоря кучу веремени потратил в пустую так и не найдя ответа скила не хвотает однозначно   
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f :
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list_cleaned)
