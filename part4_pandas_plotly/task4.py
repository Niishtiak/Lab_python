import numpy as np
import pandas as pd
import plotly.express as px
import plotly.io as pio

# Единый визуальный шаблон для всех графиков
pio.templates.default = "plotly_white"

DATA_URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"


def main():
    # Загрузка датасета
    df = pd.read_csv(DATA_URL)
    print("=== Первые 5 строк датасета ===")
    print(df.head())

    print("\n=== Информация о типах данных ===")
    print(df.dtypes)

    print("\n=== Описательная статистика ===")
    print(df.describe(include="all"))

    # 1. Пропущенные значения
    print("\n=== Пропуски до очистки ===")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    # Заполнение пропусков: числовые — медианой, категориальные — модой
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].median())

    cat_cols = df.select_dtypes(include=["object", "category"]).columns
    for col in cat_cols:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].mode()[0])

    # Удаление полных дубликатов
    dup_count = df.duplicated().sum()
    df = df.drop_duplicates()
    print(f"\nУдалено полных дубликатов: {dup_count}")

    print("\n=== Пропуски после очистки ===")
    print(int(df.isnull().sum().sum()))

    # 2. Матрица корреляции
    corr_matrix = df.select_dtypes(include=[np.number]).corr()
    print("\n=== Матрица корреляции ===")
    print(corr_matrix.round(2))

    # 3. Новый числовой столбец на основе существующих
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["ClassLabel"] = df["Pclass"].map({1: "1 класс", 2: "2 класс", 3: "3 класс"})

    # 4. Группировка по главному категориальному признаку (ClassLabel)
    group_stats = (
        df.groupby("ClassLabel")["Fare"]
        .agg(count="count", mean="mean", median="median")
        .round(2)
        .reset_index()
    )
    print("\n=== Статистика по классам кают (стоимость билета Fare) ===")
    print(group_stats)

    # 5. Сводная таблица (класс каюты x пол -> средняя стоимость билета)
    pivot_table = pd.pivot_table(
        df,
        values="Fare",
        index="ClassLabel",
        columns="Sex",
        aggfunc="mean",
    ).round(2)
    print("\n=== Сводная таблица: средняя цена билета (класс x пол) ===")
    print(pivot_table)

    # 6. Топ-5 лучших (самых дорогих билетов) среди выживших
    filtered = df[df["Survived"] == 1]
    top5 = filtered.sort_values(by="Fare", ascending=False)[
        ["Name", "ClassLabel", "Sex", "Age", "Fare", "FamilySize"]
    ].head(5)
    print("\n=== Топ-5 самых дорогих билетов среди выживших ===")
    print(top5.to_string(index=False))

    # === Интерактивная визуализация (Plotly) ===

    # График 1: Столбчатая диаграмма по группам со значениями на столбцах
    fig_bar = px.bar(
        group_stats,
        x="ClassLabel",
        y="mean",
        text="mean",
        color="ClassLabel",
        title="Средняя стоимость билета по классам кают",
        labels={"ClassLabel": "Класс каюты", "mean": "Средняя стоимость билета ($)"},
    )
    fig_bar.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig_bar.write_html("chart1_bar.html")

    # График 2: Распределение ключевой метрики (box plot — разброс и медианы)
    fig_box = px.box(
        df,
        x="ClassLabel",
        y="Fare",
        color="ClassLabel",
        title="Распределение стоимости билетов по классам кают",
        labels={"ClassLabel": "Класс каюты", "Fare": "Стоимость билета ($)"},
    )
    fig_box.write_html("chart2_distribution.html")

    # График 3: Диаграмма рассеяния (корреляция Возраст vs Стоимость) с линией тренда
    fig_scatter = px.scatter(
        df,
        x="Age",
        y="Fare",
        color="ClassLabel",
        trendline="ols" if False else None,  # без statsmodels не падает
        title="Зависимость стоимости билета от возраста пассажира",
        labels={"Age": "Возраст (лет)", "Fare": "Стоимость билета ($)", "ClassLabel": "Класс"},
        opacity=0.7,
    )
    # Добавляем простую линейную линию тренда через numpy.polyfit
    valid = df[["Age", "Fare"]].dropna()
    coef = np.polyfit(valid["Age"], valid["Fare"], 1)
    x_line = np.linspace(valid["Age"].min(), valid["Age"].max(), 100)
    y_line = coef[0] * x_line + coef[1]
    fig_scatter.add_scatter(
        x=x_line,
        y=y_line,
        mode="lines",
        name="Линия тренда",
        line=dict(color="black", width=2, dash="dash"),
    )
    fig_scatter.write_html("chart3_scatter.html")

    # График 4: Тепловая карта на основе сводной таблицы
    fig_heatmap = px.imshow(
        pivot_table,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="Viridis",
        title="Тепловая карта: средняя стоимость билета (класс каюты × пол)",
        labels={"x": "Пол", "y": "Класс каюты", "color": "Средняя цена ($)"},
    )
    fig_heatmap.write_html("chart4_heatmap.html")

    print("\nСохранены интерактивные графики:")
    print(" - chart1_bar.html")
    print(" - chart2_distribution.html")
    print(" - chart3_scatter.html")
    print(" - chart4_heatmap.html")


if __name__ == "__main__":
    main()