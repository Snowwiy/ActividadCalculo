"""
Actividad 2: Compara soluciones analíticas y numéricas.

Ecuación diferencial separable (problema de valor inicial):

    dy/dt = t * y,      y(0) = 1

Solución analítica (separación de variables):

    dy / y = t dt
    ∫ dy / y = ∫ t dt
    ln|y| = t² / 2 + C
    y(t) = K * e^(t² / 2)
    y(0) = 1  =>  K = 1
    y(t) = e^(t² / 2)

Solución numérica: método de Euler en t ∈ [0, 1] con paso h = 0.2

    y_{n+1} = y_n + h * f(t_n, y_n),   f(t, y) = t * y
"""

import math
import sys


def f(t, y):
    """Lado derecho de la EDO: dy/dt = f(t, y) = t * y."""
    return t * y


def solucion_exacta(t):
    """Solución analítica obtenida por separación de variables."""
    return math.exp(t ** 2 / 2)


def euler(f, t0, y0, h, t_final):
    """Aproxima la solución de dy/dt = f(t, y) con el método de Euler."""
    n_pasos = round((t_final - t0) / h)
    t_vals = [t0]
    y_vals = [y0]
    t, y = t0, y0
    for _ in range(n_pasos):
        y = y + h * f(t, y)
        t = round(t + h, 10)  # evita errores de redondeo en t (0.6000000001)
        t_vals.append(t)
        y_vals.append(y)
    return t_vals, y_vals


def imprimir_tabla(t_vals, y_euler):
    print(f"{'n':>2} | {'t':>4} | {'y Euler':>10} | {'y Exacta':>10} | "
          f"{'Error abs':>10} | {'Error rel %':>11}")
    print("-" * 64)
    for n, (t, ye) in enumerate(zip(t_vals, y_euler)):
        yx = solucion_exacta(t)
        err = abs(yx - ye)
        err_rel = err / abs(yx) * 100
        print(f"{n:>2} | {t:>4.1f} | {ye:>10.6f} | {yx:>10.6f} | "
              f"{err:>10.6f} | {err_rel:>10.4f}%")


def graficar(t_vals, y_euler, archivo="grafica.png"):
    """Genera la gráfica si matplotlib está instalado (opcional)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n(matplotlib no está instalado: se omite la gráfica. "
              "Instálalo con: pip install matplotlib)")
        return

    t_fino = [i / 100 for i in range(101)]
    plt.figure(figsize=(8, 5))
    plt.plot(t_fino, [solucion_exacta(t) for t in t_fino],
             label=r"Analítica  $y=e^{t^2/2}$", linewidth=2)
    plt.plot(t_vals, y_euler, "o--", label="Euler (h = 0.2)")
    plt.title(r"$dy/dt = t\,y$,  $y(0)=1$  en  $t \in [0,1]$")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(archivo, dpi=120)
    print(f"\nGráfica guardada en: {archivo}")


def main():
    # Evita errores con acentos y símbolos en la consola de Windows
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    t0, y0 = 0.0, 1.0
    h = 0.2
    t_final = 1.0

    print("EDO: dy/dt = t*y,  y(0) = 1")
    print("Solución exacta: y(t) = e^(t^2/2)")
    print(f"Método de Euler con h = {h} en t ∈ [{t0}, {t_final}]\n")

    t_vals, y_euler = euler(f, t0, y0, h, t_final)
    imprimir_tabla(t_vals, y_euler)

    y_final_exacta = solucion_exacta(t_final)
    print(f"\nEn t = {t_final}: Euler = {y_euler[-1]:.6f}, "
          f"Exacta = {y_final_exacta:.6f}, "
          f"Error = {abs(y_final_exacta - y_euler[-1]):.6f}")

    graficar(t_vals, y_euler)


if __name__ == "__main__":
    main()
