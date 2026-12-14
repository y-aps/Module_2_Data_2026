# Отчёт кофейни «Зерно», версия 4 — после занятия 4.
# Здесь функции, которые вы написали на занятиях. Подключайте их так: from report import share
import numpy as np
import pandas as pd


# Занятие 1: доля каждого значения в общей сумме, %
def share(values):
    part = values / values.sum() * 100
    return np.round(part, 1)


# Занятие 2: открыть файл из папки data
def load(name):
    table = pd.read_csv("data/" + name)
    print("Загружен файл", name, "— строк:", len(table))
    return table


# Занятие 3: выбрать строки, где в столбце column стоит одно из значений списка values
def select(table, column, values):
    mask = table[column].isin(values)
    return table[mask]


# Занятие 4: очистить таблицу заказов: столбцы, текст, дубликаты, пропуски, типы
def clean(table):
    table = table.copy()
    table.columns = table.columns.str.strip().str.lower().str.replace(" ", "_")
    table["drink"] = table["drink"].str.strip().str.lower()
    table = table.drop_duplicates()
    table = table.dropna(subset=["cups"])
    table["payment"] = table["payment"].fillna("не указано")
    table["cups"] = table["cups"].astype(int)
    table["price"] = table["price"].astype(str).str.replace(" тг", "").astype(int)
    return table
