import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad


def main():
    # Входные данные датчика в теплице (часы с пропусками и температура в °C)
    hours_measured = np.array([0, 2, 5, 7, 10, 13, 15, 18, 21, 23], dtype=float)
    temp_measured = np.array([15.2, 14.5, 14.0, 16.4, 21.8, 26.5, 27.3, 23.6, 18.9, 16.5], dtype=float)

    # 1. Восстановление температуры на каждый час (кубический сплайн)
    spline = CubicSpline(hours_measured, temp_measured)
    hours_full = np.arange(0, 24, 1, dtype=float)
    temp_full = spline(hours_full)

    print("=== Восстановленная температура по часам ===")
    for h, t in zip(hours_full, temp_full):
        print(f"{int(h):02d}:00 -> {t:.2f} °C")

    # 2. Поиск минимума и максимума (scipy.optimize)
    res_min = minimize_scalar(spline, bounds=(0, 23), method="bounded")
    res_max = minimize_scalar(lambda x: -spline(x), bounds=(0, 23), method="bounded")

    t_min_hour, t_min_val = res_min.x, spline(res_min.x)
    t_max_hour, t_max_val = res_max.x, spline(res_max.x)

    print("\n=== Экстремумы температуры ===")
    print(f"Минимум:  {t_min_val:.2f} °C в {int(t_min_hour):02d}:{int((t_min_hour % 1) * 60):02d}")
    print(f"Максимум: {t_max_val:.2f} °C в {int(t_max_hour):02d}:{int((t_max_hour % 1) * 60):02d}")

    # 3. Средняя температура за день (scipy.integrate)
    integral_val, _ = quad(spline, 0, 23)
    avg_temp = integral_val / 23.0
    print(f"\nСредняя температура за день (интеграл): {avg_temp:.2f} °C")

    # 4. Точное время пересечения отметки 22 °C (scipy.optimize.root_scalar)
    threshold = 22.0
    crossings = []
    # Ищем смену знака (spline(h) - threshold) на каждом часовом интервале
    for i in range(23):
        a, b = float(i), float(i + 1)
        fa, fb = spline(a) - threshold, spline(b) - threshold
        if fa * fb <= 0:
            sol = root_scalar(lambda x: spline(x) - threshold, bracket=[a, b], method="brentq")
            if sol.converged:
                crossings.append(sol.root)

    print(f"\n=== Пересечение нормы {threshold:.1f} °C ===")
    if crossings:
        for c in crossings:
            hh = int(c)
            mm = int(round((c - hh) * 60))
            if mm == 60:
                hh += 1
                mm = 0
            print(f"Температура пересекла {threshold:.1f} °C в {hh:02d}:{mm:02d} (t = {c:.3f} ч)")
    else:
        print("Пересечений не найдено.")

    # 5. График
    hours_smooth = np.linspace(0, 23, 500)
    temp_smooth = spline(hours_smooth)

    plt.figure(figsize=(10, 6))
    plt.plot(hours_smooth, temp_smooth, label="Интерполированная кривая температуры", color="#1f77b4", linewidth=2)
    plt.scatter(hours_measured, temp_measured, color="#ff7f0e", s=60, zorder=5, label="Исходные показания датчика")
    plt.scatter([t_min_hour], [t_min_val], color="blue", s=90, zorder=6, label=f"Минимум ({t_min_val:.1f} °C)")
    plt.scatter([t_max_hour], [t_max_val], color="red", s=90, zorder=6, label=f"Максимум ({t_max_val:.1f} °C)")
    plt.axhline(threshold, color="green", linestyle="--", linewidth=1.8, label=f"Норма ({threshold:.0f} °C)")

    for c in crossings:
        plt.scatter([c], [threshold], color="green", s=60, zorder=6)

    plt.title("Температура в теплице за сутки (интерполяция и анализ SciPy)")
    plt.xlabel("Время, ч")
    plt.ylabel("Температура, °C")
    plt.xticks(range(0, 24, 2))
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("temperature_plot.png", dpi=150)
    print("\nГрафик сохранён в temperature_plot.png")
    plt.show()


if __name__ == "__main__":
    main()