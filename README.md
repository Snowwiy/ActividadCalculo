# Actividad 2: Compara Soluciones Analíticas y Numéricas

Este repositorio resuelve una **ecuación diferencial separable** de dos formas y compara los resultados:

1. **Analíticamente**, con el método de **separación de variables** (solución exacta).
2. **Numéricamente**, con el **método de Euler** en el intervalo `t ∈ [0, 1]` con paso `h = 0.2`.

## El problema

Se eligió el siguiente problema de valor inicial:

$$
\frac{dy}{dt} = t\,y, \qquad y(0) = 1
$$

Es separable porque el lado derecho se puede escribir como el producto de una función de `t` por una función de `y`: `f(t, y) = g(t)·h(y)` con `g(t) = t` y `h(y) = y`.

## 1. Solución analítica (separación de variables)

1. Separar las variables, dejando `y` de un lado y `t` del otro:

$$
\frac{dy}{y} = t\,dt
$$

2. Integrar ambos lados:

$$
\int \frac{dy}{y} = \int t\,dt \quad\Longrightarrow\quad \ln|y| = \frac{t^2}{2} + C
$$

3. Despejar `y`:

$$
y(t) = K\,e^{t^2/2}, \qquad K = \pm e^{C}
$$

4. Aplicar la condición inicial `y(0) = 1`:

$$
1 = K\,e^{0} \quad\Longrightarrow\quad K = 1
$$

**Solución exacta:**

$$
y(t) = e^{t^2/2}
$$

## 2. Solución numérica (método de Euler)

El método de Euler aproxima la solución avanzando con la pendiente en el punto actual:

$$
y_{n+1} = y_n + h\,f(t_n, y_n) = y_n + h\,t_n\,y_n, \qquad t_{n+1} = t_n + h
$$

Con `h = 0.2`, `t0 = 0`, `y0 = 1` se hacen 5 pasos hasta `t = 1`:

| n | tₙ  | Cálculo                       | yₙ (Euler) |
|---|-----|-------------------------------|------------|
| 0 | 0.0 | —                             | 1.000000   |
| 1 | 0.2 | 1 + 0.2·(0.0)(1)              | 1.000000   |
| 2 | 0.4 | 1 + 0.2·(0.2)(1)              | 1.040000   |
| 3 | 0.6 | 1.04 + 0.2·(0.4)(1.04)        | 1.123200   |
| 4 | 0.8 | 1.1232 + 0.2·(0.6)(1.1232)    | 1.257984   |
| 5 | 1.0 | 1.257984 + 0.2·(0.8)(1.257984)| 1.459261   |

## 3. Comparación de resultados

| t   | y Euler  | y Exacta | Error absoluto | Error relativo |
|-----|----------|----------|----------------|----------------|
| 0.0 | 1.000000 | 1.000000 | 0.000000       | 0.00 %         |
| 0.2 | 1.000000 | 1.020201 | 0.020201       | 1.98 %         |
| 0.4 | 1.040000 | 1.083287 | 0.043287       | 4.00 %         |
| 0.6 | 1.123200 | 1.197217 | 0.074017       | 6.18 %         |
| 0.8 | 1.257984 | 1.377128 | 0.119144       | 8.65 %         |
| 1.0 | 1.459261 | 1.648721 | 0.189460       | 11.49 %        |

### Análisis

- El método de Euler **subestima** la solución en todo el intervalo. La solución exacta es convexa (crece cada vez más rápido) y Euler usa la pendiente del inicio de cada paso, que siempre es menor que la pendiente real a lo largo del paso.
- El error **se acumula** paso a paso: empieza en ~2 % en `t = 0.2` y llega a ~11.5 % en `t = 1`.
- Euler es un método de **primer orden**: su error global es proporcional a `h`. Si se reduce el paso (por ejemplo `h = 0.1` o `h = 0.01`), la aproximación se acerca a la solución exacta, a cambio de hacer más cálculos.

## Cómo ejecutar el código

Requisitos: Python 3. La gráfica es opcional y necesita `matplotlib`.

```bash
python euler_vs_analitica.py
```

Para generar también la gráfica (`grafica.png`) comparando ambas soluciones:

```bash
pip install matplotlib
python euler_vs_analitica.py
```

## Archivos

- `euler_vs_analitica.py`: código con la solución exacta, el método de Euler, la tabla comparativa y la gráfica.
- `README.md`: este documento con la explicación del problema.
