# Fase 5 – Evaluación Final POA · Fundamentos de Programación (213022)

**Universidad Nacional Abierta y a Distancia – UNAD**
Estudiante: María Camila Barrios Borrero · Programa: Ingeniería Electrónica

## Problema 5: Horas trabajadas y clasificación de la jornada laboral

Una matriz registra las horas trabajadas por un equipo durante la semana con el formato
`[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]`.
El programa calcula el total de horas semanales de cada persona y clasifica su jornada:

- **Sobretiempo**: más de 40 horas semanales.
- **Horario estándar**: 40 horas o menos.

## Estructura de la solución

| Función | Tarea |
|---|---|
| `calcular_total_horas(fila)` | Suma las horas de lunes a viernes con un ciclo `for`. |
| `clasificar_jornada(total)` | Aplica la regla de negocio con `if-else`. |
| `evaluar_recurso(fila)` | Calcula el total y clasifica la jornada de un recurso. |
| `validar_matriz(matriz)` | Verifica que los datos sean numéricos y estén entre 0 y 24. |
| `mostrar_registro(matriz)` | Imprime la matriz de horas diarias. |
| `mostrar_informe(matriz)` | Imprime nombre, total y clasificación de cada recurso. |

## Cómo ejecutar

Requiere Python 3.

```bash
python fase5_horas_trabajadas.py
```

## Ejemplo de salida

```
INFORME SEMANAL DE JORNADA LABORAL
Recurso          Total horas   Clasificación
------------------------------------------------
Ana Gómez               40.0   Horario estándar
Carlos Rojas            45.5   Sobretiempo
Laura Pérez             33.0   Horario estándar
Jorge Medina            43.0   Sobretiempo
------------------------------------------------
Umbral de jornada estándar: 40 horas semanales
Recursos en sobretiempo: 2 de 4
```
