# Отчёт кофейни «Зерно», версия 11 — после занятия 11.
# Здесь функции, которые вы написали на занятиях. Подключайте их так: from report import share
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats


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


# Занятие 5: сумма заказа, дата, месяц, будний день или выходной
def add_columns(table, date_format="%Y-%m-%d"):
    table = table.copy()
    table["total"] = table["cups"] * table["price"]
    table["date"] = pd.to_datetime(table["date"], format=date_format)
    table["month"] = table["date"].dt.month
    table["day_type"] = np.where(table["date"].dt.day_of_week >= 5, "выходной", "будний")
    return table


# Занятие 6: себестоимость из меню и прибыль заказа
def add_profit(table, menu, missing_cost=400):
    result = table.merge(menu, on="drink", how="left")
    result["cost"] = result["cost"].fillna(missing_cost)
    result["profit"] = (result["price"] - result["cost"]) * result["cups"]
    print("Строк до и после:", len(table), "->", len(result))
    return result


# Занятие 7: главные числа столбца одной строкой текста
def summary(table, column="total"):
    values = table[column]
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    upper = q3 + 1.5 * (q3 - q1)
    return (f"Медиана: {round(values.median())}. Половина значений: от {round(q1)} до {round(q3)}. "
            f"Выше границы {round(upper)}: {(values > upper).sum()}")


# Занятие 8: заказы, выручка и доля каждой группы
def by_group(table, column):
    groups = table.groupby(column).agg(orders=("total", "count"), revenue=("total", "sum"))
    groups["share"] = share(groups["revenue"])
    return groups.sort_values("revenue", ascending=False).reset_index()


# Занятие 9: график выручки по группам; groups — результат by_group()
def chart(groups, column):
    groups = groups.sort_values("revenue")
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.barh(groups[column], groups["revenue"] / 1000)
    ax.set_title("Выручка «Зерна»: заказы через сайт")
    ax.set_xlabel("тыс. тг")
    plt.tight_layout()
    plt.close(fig)
    return fig


# Занятие 10: средние в выходные и в будни и p-value: случайна ли разница
def weekend_test(table, value="total"):
    weekend = table[table["day_type"] == "выходной"][value]
    weekday = table[table["day_type"] == "будний"][value]
    t, p = stats.ttest_ind(weekend, weekday, equal_var=False)
    return round(weekend.mean(), 1), round(weekday.mean(), 1), round(p, 4)


# Занятие 11: заказы и выручка по часам
def by_hour(table):
    table = table.copy()
    table["hour"] = table["time"].str[:2].astype(int)
    hours = table.groupby("hour").agg(orders=("total", "count"), revenue=("total", "sum"))
    return hours.reset_index()
