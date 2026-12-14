# Отчёт кофейни «Зерно», версия 1 — после занятия 1.
# Здесь функции, которые вы написали на занятиях. Подключайте их так: from report import share
import numpy as np


# Занятие 1: доля каждого значения в общей сумме, %
def share(values):
    part = values / values.sum() * 100
    return np.round(part, 1)
