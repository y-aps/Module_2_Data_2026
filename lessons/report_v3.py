# Отчёт кофейни «Зерно», версия 3 — после занятия 3.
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
