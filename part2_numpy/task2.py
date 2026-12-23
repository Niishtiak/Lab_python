import numpy as np


def main():
    rng = np.random.default_rng(42)

    students = [f"Студент_{i:02d}" for i in range(1, 23)]  # 22 студента
    subjects = ["Матанализ", "Физика", "Программирование", "БД", "Английский"]  # 5 предметов

    # Генерируем оценки по 10-балльной шкале (от 4 до 10)
    grades = rng.integers(4, 11, size=(len(students), len(subjects)))

    print("=== Таблица оценок (22 студента x 5 предметов) ===")
    header = f"{'Студент':<12} " + " ".join(f"{sub[:10]:>10}" for sub in subjects) + f" {'Средний':>8}"
    print(header)
    print("-" * len(header))

    student_means = np.mean(grades, axis=1)
    for i, name in enumerate(students):
        row = " ".join(f"{grades[i, j]:>10d}" for j in range(len(subjects)))
        print(f"{name:<12} {row} {student_means[i]:>8.2f}")

    # Лучшие и худшие студенты
    best_score = np.max(student_means)
    worst_score = np.min(student_means)
    best_indices = np.where(student_means == best_score)[0]
    worst_indices = np.where(student_means == worst_score)[0]

    print("\n=== Лучшие и худшие студенты ===")
    print(f"Лучший средний балл ({best_score:.2f}): " + ", ".join(students[i] for i in best_indices))
    print(f"Худший средний балл ({worst_score:.2f}): " + ", ".join(students[i] for i in worst_indices))

    # Средний балл по предметам
    subject_means = np.mean(grades, axis=0)
    easiest_idx = int(np.argmax(subject_means))
    hardest_idx = int(np.argmin(subject_means))

    print("\n=== Средний балл по предметам ===")
    for sub, mean_val in zip(subjects, subject_means):
        print(f"{sub:<18}: {mean_val:.2f}")

    print(f"\nСамая простая дисциплина: {subjects[easiest_idx]} ({subject_means[easiest_idx]:.2f})")
    print(f"Самая сложная дисциплина: {subjects[hardest_idx]} ({subject_means[hardest_idx]:.2f})")

    # Распределение стипендиального фонда
    # Допущение: минимальная оценка для стипендии >= 6;
    # повышенная: средний >= 8.5, базовая: средний >= 7.0
    total_fund = 5000.0  # общий фонд в BYN (условно)
    min_grades = np.min(grades, axis=1)

    weights = np.zeros(len(students))
    for i in range(len(students)):
        if min_grades[i] >= 6:
            if student_means[i] >= 8.5:
                weights[i] = 1.5  # повышенная стипендия
            elif student_means[i] >= 7.0:
                weights[i] = 1.0  # базовая стипендия

    print(f"\n=== Распределение стипендиального фонда ({total_fund:.2f} руб.) ===")
    if np.sum(weights) == 0:
        print("Нет студентов, претендующих на стипендию.")
    else:
        unit_scholarship = total_fund / np.sum(weights)
        scholarships = weights * unit_scholarship

        for i, name in enumerate(students):
            if scholarships[i] > 0:
                category = "повышенная" if weights[i] == 1.5 else "базовая"
                print(f"{name:<12} | ср. балл: {student_means[i]:.2f} | {category:<10} | {scholarships[i]:>7.2f} руб.")

        print(f"\nВсего получателей: {np.count_nonzero(scholarships)} из {len(students)}")
        print(f"Распределено всего: {np.sum(scholarships):.2f} руб.")


if __name__ == "__main__":
    main()