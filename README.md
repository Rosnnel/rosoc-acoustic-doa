# Estimación de la dirección de llegada de una señal acústica con RoSoC

Al ubicar dos micrófonos a la misma distancia de una fuente de sonido, la onda que se propaga directamente desde la fuente llega a ambos en el mismo instante. Si se desplaza la fuente hacia uno de los micrófonos, la onda recorre una distancia menor para llegar a este y se registra primero en su salida. A partir de la diferencia entre los tiempos de llegada se puede estimar la dirección de la cual proviene el sonido.

Para una señal sinusoidal se puede determinar este retardo comparando la posición que ocupa cada señal dentro de su periodo. Si una de ellas se encuentra adelantada un cuarto de periodo con respecto a la otra, por ejemplo, la diferencia de fase es de 90°. Para relacionar este desfase con la ubicación de la fuente se requiere conocer también la frecuencia de la señal y la separación entre los micrófonos.

## Adquisición de las dos señales

Para procesar las señales en un sistema digital es necesario tomar muestras de la tensión entregada por cada micrófono y representar sus valores mediante números. Cuando se utiliza un mismo conversor analógico a digital para los dos canales, se selecciona primero uno de ellos y posteriormente el otro. En consecuencia, aun si la onda llega a los dos micrófonos en el mismo instante, las muestras corresponden a instantes diferentes.

En [RoSoC](https://github.com/Rosnnel/RoSoC) se integran el procesador que realiza los cálculos, las memorias y los periféricos que permiten adquirir los datos. Para estudiar el efecto del muestreo sucesivo se utilizaron dos señales simuladas. En el procedimiento de la figura se tiene en cuenta el instante de adquisición de cada muestra al calcular las componentes en fase y en cuadratura (I/Q). Estas componentes se obtienen al comparar la señal con dos referencias de la misma frecuencia separadas un cuarto de periodo y permiten determinar la fase de cada canal.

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

En el modelo de onda plana utilizado en la simulación, la dirección frontal se toma perpendicular a la recta que une los micrófonos. Si el ángulo de llegada con respecto a esta dirección es θ y la distancia entre los micrófonos es d, la diferencia entre los recorridos es `d · sen(θ)`. Al dividir esta distancia por la velocidad de propagación c se obtiene el retardo. Para una frecuencia f, la diferencia de fase correspondiente, expresada en grados, es `360 · f · d · sen(θ) / c`.

El [programa de verificación](verificar.py) utiliza esta relación para contrastar el ángulo conocido de cada escena con los resultados almacenados.

| Escena | Resultado en ambas configuraciones |
|---|---|
| Frontal y laterales | 0°, −45°, +45° |
| Ruido con la fuente a 25° | 26° |
| Ganancia y nivel distintos a 30° | 30° |
| Recorte | Código 2 |
| Silencio o canal inactivo | Código 3 |
| Frecuencia fuera de banda | Código 4 |

Desde la raíz del repositorio se ejecuta `python3 verificar.py`. Al finalizar se debe obtener `PASS 10 estimaciones y 8 rechazos`. Cuando la medición se descarta, el valor 999 identifica la ausencia de una estimación válida. El código de rechazo permite determinar por qué se descartó la ventana.

Cada una de las nueve condiciones se simuló con el procesador configurado para ejecutar instrucciones por una o por dos vías. Los 18 registros permiten comprobar los resultados de estas simulaciones. Una fuente ubicada al frente y otra ubicada detrás del arreglo pueden producir la misma diferencia de recorridos, por lo que estas dos señales por sí solas no permiten distinguir ambas posiciones. Para establecer la precisión de un montaje físico se requiere caracterizar los sensores y su ubicación.

Diseño y desarrollo de Rosnnel Moncada. La [licencia de estudio individual](LICENSE) permite estudiar y modificar el material en privado. La docencia institucional que requiera autorización se ofrece mediante licencia de pago. El uso comercial se acuerda por separado.
