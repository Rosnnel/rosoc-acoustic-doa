# Estimación de la dirección de llegada de una señal acústica con RoSoC

Cuando una onda acústica incide sobre dos micrófonos separados una distancia conocida, la diferencia entre los recorridos de la onda da lugar a un retardo entre las señales adquiridas. Para una señal sinusoidal de frecuencia conocida, este retardo se puede relacionar con la diferencia de fase y, a partir de ella, estimar el ángulo de incidencia.

Si se utiliza un conversor analógico digital multiplexado, la adquisición de los dos canales se realiza en instantes diferentes. Por lo tanto, aun cuando la fuente se encuentre frente a los micrófonos y la onda llegue a ambos simultáneamente, se presentará una diferencia de fase asociada al proceso de adquisición.

```mermaid
flowchart LR
    A["Dos canales simulados"] --> B["Muestras y tiempos"]
    B --> C["Proyección I/Q"]
    C --> D["Diferencia de fase"]
    D --> E["Ángulo o rechazo"]
```

## Efecto del instante de muestreo

En la simulación se utilizó una señal de 1 kHz, una separación de 8 cm y una velocidad de propagación de 343 m/s. El periodo de la señal es de 1 ms, de manera que una separación de 62,5 µs entre las muestras equivale a 1/16 del periodo, es decir, a 22,5° de fase. Si se atribuyera la totalidad de este desfase a la propagación de la onda, se obtendría un ángulo diferente de cero para una fuente ubicada al frente.

Para observar este efecto se pueden consultar las filas `broadside` del [registro de simulaciones](escenas.csv). La columna `uncompensated_phase_deg` contiene la diferencia de fase antes de tener en cuenta el instante de adquisición. La columna `phase_deg` corresponde al valor compensado y `angle_deg` a la dirección calculada. En ambas configuraciones se obtiene una dirección de 0°.

## Comprobación de los resultados

Para una distancia d entre micrófonos, una frecuencia f y una velocidad de propagación c, la diferencia de fase en grados se calcula como `360 · f · d · sen(θ) / c`. El ángulo θ se mide con respecto a la dirección frontal. El [programa de verificación](verificar.py) utiliza esta relación para contrastar el ángulo conocido de cada escena con los resultados almacenados.

| Escena | Resultado en ambas configuraciones |
|---|---|
| Frontal y laterales | 0°, −45°, +45° |
| Ruido con la fuente a 25° | 26° |
| Ganancia y nivel distintos a 30° | 30° |
| Recorte | Código 2 |
| Silencio o canal inactivo | Código 3 |
| Frecuencia fuera de banda | Código 4 |

Desde la raíz del repositorio se ejecuta `python3 verificar.py`. Al finalizar se debe obtener `PASS 10 estimaciones y 8 rechazos`. Cuando la medición se descarta, el valor 999 identifica la ausencia de una estimación válida. El código de rechazo permite determinar por qué se descartó la ventana.

Los 18 registros corresponden a nueve condiciones simuladas con una y dos vías de ejecución. La verificación utiliza estos registros y conserva la ambigüedad entre frente y espalda propia de esta disposición de dos micrófonos. Para establecer la precisión de un montaje físico se requiere caracterizar los sensores y su ubicación.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
