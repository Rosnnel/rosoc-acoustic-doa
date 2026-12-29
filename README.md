# RoSoC · Dirección de llegada con dos micrófonos

Un ADC multiplexado registra dos canales en instantes distintos. En la simulación de una fuente frontal, ese desfase equivale a **22,5° de fase** a 1 kHz. Al compensar el instante de captura, la dirección estimada vuelve a **0°**.

```mermaid
flowchart LR
    A["Dos canales simulados"] --> B["Muestras y tiempos"]
    B --> C["Proyección I/Q"]
    C --> D["Diferencia de fase"]
    D --> E["Ángulo o rechazo"]
```

## Comprobar las decisiones

Ejecuta `python3 verificar.py` desde esta carpeta. El [verificador independiente](verificar.py) lee [18 registros resumidos](escenas.csv) de la simulación original con una y dos vías. Comprueba los límites de fase, el ángulo y las razones de rechazo. La salida es `PASS 10 estimaciones y 8 rechazos`.

| Escena | Resultado en ambas configuraciones |
|---|---|
| Frontal y laterales | 0°, −45°, +45° |
| Ruido con la fuente a 25° | 26° |
| Ganancia y nivel distintos a 30° | 30° |
| Recorte | Código 2 |
| Silencio o canal inactivo | Código 3 |
| Frecuencia fuera de banda | Código 4 |

Para una onda plana, la fase en grados equivale a `360 · frecuencia · distancia · sen(ángulo) / velocidad`. Aquí la separación es de 8 cm y la velocidad de referencia es 343 m/s. El valor 999 indica una estimación descartada. El experimento tiene ambigüedad entre frente y espalda.

Esta edición verifica resultados guardados de simulación. La calibración física y la ejecución del sistema integrado quedan fuera de este ejemplo.

Rosnnel Moncada · [Licencia de estudio individual](LICENSE). Docencia institucional y uso comercial por acuerdo separado cuando se requiera autorización.
