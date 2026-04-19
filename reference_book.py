# import csv
# import re
# from pprint import pprint

# with open("phonebook_raw.csv", encoding="utf-8") as f:
#     rows = csv.reader(f, delimiter=",")
#     contacts_list = list(rows)

# header = contacts_list[0]
# data = contacts_list[1:]
# temp_list = []

# phone_pattern = r"(\+7|8)?\s*\(*(\d{3})\)*[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?доб\.\s*(\d+)\)?)?"
# phone_sub = r"+7(\2)\3-\4-\5"

# for row in data:
#     full_name = " ".join(row[:3]).split()
#     while len(full_name) < 3:
#         full_name.append("")
    
#     phone_raw = row[5]
#     formatted_phone = re.sub(phone_pattern, phone_sub, phone_raw)
#     match = re.search(phone_pattern, phone_raw)
#     if match and match.group(7):
#         formatted_phone += f" доб.{match.group(7)}"

#     new_row = [
#         full_name[0],
#         full_name[1],
#         full_name[2],
#         row[3],
#         row[4],
#         formatted_phone,
#         row[6]
#     ]
#     temp_list.append(new_row)

# contacts_dict = {}
# for person in temp_list:
#     key = (person[0], person[1])
#     if key not in contacts_dict:
#         contacts_dict[key] = person
#     else:
#         for i in range(2, 7):
#             if not contacts_dict[key][i] and person[i]:
#                 contacts_dict[key][i] = person[i]

# final_contacts = [header] + list(contacts_dict.values())

# with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
#     datawriter = csv.writer(f, delimiter=',')
#     datawriter.writerows(final_contacts)

# pprint(final_contacts)



import csv
import re
from pprint import pprint

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

header = contacts_list[0]
data = contacts_list[1:]
temp_list = []

phone_pattern = r"(\+7|8)?\s*\(*(\d{3})\)*[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?доб\.\s*(\d+)\)?)?"
phone_sub = r"+7(\2)\3-\4-\5"

for row in data:
    full_name = " ".join(row[:3]).split()
    while len(full_name) < 3:
        full_name.append("")
    
    # 2. Форматирование телефона
    phone_raw = row[5]
    formatted_phone = re.sub(phone_pattern, phone_sub, phone_raw)
    match = re.search(phone_pattern, phone_raw)
    if match and match.group(7):
        formatted_phone += f" доб.{match.group(7)}"

    new_row = [
        full_name[0],    # lastname
        full_name[1],    # firstname
        full_name[2],    # surname
        row[3],          # organization
        row[4],          # position
        formatted_phone, # phone
        row[6]           # email
    ]
    temp_list.append(new_row)

# 3. Объединение
contacts_dict = {}
for person in temp_list:
    key = (person[0], person[1])
    if key not in contacts_dict:
        contacts_dict[key] = person
    else:
        # дубль, объединяем пустые поля
        for i in range(2, 7):
            if not contacts_dict[key][i] and person[i]:
                contacts_dict[key][i] = person[i]

final_contacts = [header] + list(contacts_dict.values())

with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(final_contacts)

pprint(final_contacts)