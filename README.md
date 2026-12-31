# RoSoC · Estimación de la dirección de llegada de una señal acústica

RoSoC Acoustic DoA es una aplicación de procesamiento digital de señales que permite estimar la dirección de llegada de una onda acústica mediante dos micrófonos. En este repositorio se presentan los resultados de simulación obtenidos con [RoSoC](https://github.com/Rosnnel/RoSoC) y el programa que permite comprobar las estimaciones para las configuraciones de una y dos vías de ejecución.

El ángulo de llegada se determina a partir de la diferencia de fase entre las señales adquiridas. Para ello se tienen en cuenta dos intervalos de tiempo. El primero corresponde a la diferencia entre los tiempos que tarda la onda en llegar a cada micrófono. El segundo se debe a que, al utilizar un mismo conversor analógico a digital para los dos canales, las muestras se adquieren en instantes diferentes.

## Adquisición y estimación de la fase

En la simulación los micrófonos están separados 8 cm y la señal tiene una frecuencia de 1 kHz. Al ubicar la fuente frente al punto medio entre los dos micrófonos, la onda recorre la misma distancia para llegar a ambos. En estas condiciones, la diferencia de fase debida a la propagación es cero.

El periodo de la señal es de 1 ms. Como la muestra del segundo canal se toma 62,5 µs después de la primera, durante este intervalo la señal ha completado 1/16 de un periodo. Por esta razón, aun con la fuente al frente, se obtienen 22,5° de diferencia de fase entre las muestras.

En la figura se muestra cómo se utilizan los instantes de adquisición al calcular las componentes en fase y en cuadratura (I/Q) de cada canal. Estas componentes permiten determinar la fase de las dos señales y posteriormente la diferencia que se utiliza para estimar la dirección de llegada.

```mermaid
flowchart LR
    A["Dos canales simulados"] --> B["Muestras y tiempos"]
    B --> C["Proyección I/Q"]
    C --> D["Diferencia de fase"]
    D --> E["Ángulo o rechazo"]
```

En el [registro de simulaciones](escenas.csv) las dos filas identificadas como `broadside` corresponden al caso anterior. La columna `uncompensated_phase_deg` contiene el desfase inicial y `phase_deg` el valor obtenido al tener en cuenta los instantes de adquisición. Para las dos configuraciones del procesador se obtiene un ángulo de 0° en `angle_deg`.

## Cálculo del ángulo de llegada

En el modelo de onda plana se mide el ángulo θ con respecto a la perpendicular a la recta que une los micrófonos. Para una separación d, la diferencia entre los recorridos de la onda es `d · sen(θ)`. Al dividirla por la velocidad de propagación c se obtiene el retardo. Para una señal de frecuencia f, la diferencia de fase en grados está dada por `360 · f · d · sen(θ) / c`.

El [programa de verificación](verificar.py) utiliza una velocidad de propagación de 343 m/s y el ángulo conocido de cada escena para comprobar la fase y la dirección almacenadas. Cuando la señal adquirida no reúne las condiciones necesarias para realizar la estimación se verifica la causa del rechazo.

| Escena | Resultado en ambas configuraciones |
|---|---|
| Frontal y laterales | 0°, −45°, +45° |
| Ruido con la fuente a 25° | 26° |
| Ganancia y nivel distintos a 30° | 30° |
| Recorte | Código 2 |
| Silencio o canal inactivo | Código 3 |
| Frecuencia fuera de banda | Código 4 |

Al ejecutar `python3 verificar.py` se comprueban los 18 registros, correspondientes a nueve condiciones simuladas con cada configuración. El resultado esperado es `PASS 10 estimaciones y 8 rechazos`. En los registros descartados se utiliza el valor 999 para indicar la ausencia de una estimación válida.

Dos fuentes situadas a lados opuestos de la recta que une los micrófonos pueden producir la misma diferencia de recorridos. Esta disposición conserva, por lo tanto, la ambigüedad entre el frente y la parte posterior del arreglo. La precisión de un montaje físico dependerá además de las características y la ubicación de los micrófonos.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
