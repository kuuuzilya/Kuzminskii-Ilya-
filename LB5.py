import csv
import re

def task1():
    file = open('task1-ru.txt', 'r', encoding="utf-8").read()

    digits = re.findall(r'(?<![.,]|[0-9])[0-9](?![.,/][0-9]|[0-9])', file)

    digits_alpha = re.findall(r'\b(?=\w*[^\W\d_])(?=\w*\d)\w+\b', file)

    print('Задание1\n', digits, '\n', digits_alpha, '\n')

def task2():
    html = open('task2.html', 'r', encoding="utf-8").read()

    image_links = re.findall(r"""https?://\S+\.(?:png|jpg|jpeg|webp|svg)""", html, re.IGNORECASE)

    print('Задание 2\n', image_links, '\n')

def task3():
    table = open('task3.txt', 'r', encoding="utf-8").read()

    IDs = ids = re.findall(r"(?<![\d.-])\b\d+\b(?![\d.-])", table)
    surnames = re.findall(r"\b[A-Z][a-z]+\b", table)
    emails = re.findall(r"\b[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}\b", table)
    dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", table)
    sites = re.findall(r"https?://[^\s]+", table)

    records = zip(IDs, surnames, emails, dates, sites)

    csvtable = open('csvtable.csv', 'w', encoding="utf-8", newline='')
    writer = csv.writer(csvtable, delimiter=';')
    writer.writerow(['ID', 'Фамилия', 'Email', 'Дата', 'Сайт'])
    writer.writerows(records)

task1()
task2()
task3()