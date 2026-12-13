# Resultado de etapa B — prueba acotada Lider

Fecha local: 27 de octubre de 2026. Prueba ejecutada por autorización explícita del usuario. Tres subcategorías observadas en etapa A: Arroz, Detergente Líquido y Paltas. Límites respetados: dos tandas por ruta y diez fichas únicas en total. Sin descarga masiva, compras o programación.

Contexto: Peñalolén por declaración actual del usuario sobre la dirección guardada; Despacho a Domicilio visible en la sesión. No se guardó dirección exacta ni cabecera de cuenta. La referencia desde local a Peñalolén en las fichas no se usa por sí sola como prueba de destino. No se cambia geografía de los precios históricos.

Inicio UTC: 2026-10-27T16:05:43.909Z. Fin de navegación UTC: 2026-10-27T16:07:47.260Z. Intervalo de navegación observado: 123 segundos, con lectura y verificaciones manuales asistidas; no es un rendimiento validado de un descargador ni permite estimar directamente el catálogo completo.

## Alcance y conteos

| Subcategoría | Total anunciado por sitio | Tandas | Apariciones conservadas | Códigos únicos en muestra de listado | Fichas únicas |
|---|---:|---:|---:|---:|---:|
| Arroz | 29 | 2 | 19 | 12 | 3 |
| Detergente Líquido | 84 | 2 | 19 | 12 | 4 |
| Paltas | 5 | 2 | 10 | 5 | 3 |

Se conservaron 48 apariciones de 29 códigos distintos en los listados de muestra y diez fichas. No son 48 SKU. Los totales anunciados (29/84/5) son señales del sitio, no un catálogo completo verificado. En Paltas la muestra observó los cinco códigos anunciados; no se extrapola una garantía de exhaustividad.

El listado mostró inicialmente siete tarjetas de Arroz, siete de Detergente Líquido y cinco de Paltas. La segunda tanda, tras End una vez por listado, mostró doce, doce y cinco respectivamente. La URL permaneció igual: se verificó carga adicional parcial, no un paginador completo. La navegación cambió el orden de algunas tarjetas; la unión por código evita duplicarlas. No se solicitaron más tandas para completar el total, por el límite autorizado. El orden era Más relevantes, no Más vendidos.

Un intento inicial de desplazamiento con coordenadas fuera del área no tuvo efecto; se utilizó End para la segunda tanda. No se abrieron páginas adicionales por ese intento. En la primera ficha, Detalles abrió la información de retracto; se cerró. Los atributos se leyeron en las secciones Información del producto/Especificaciones, sin necesidad de ese diálogo. Los carruseles de productos relacionados se excluyeron de la muestra y no se abrieron.

## Precios y atributos

Se preservan código fuente, marca, título, Item cuando aparece, contenido y presentación publicados, categoría del listado, breadcrumb de ficha, precios y unidad de referencia. SKU y GTIN confirmados quedan vacíos: el código de URL no se rebautiza SKU/GTIN. La clasificación de la ficha puede diferir de la ruta de descubrimiento (Ariel aparece en Más Sustentables): conservar ambas pertenencias.

Los diez precios se tratan como finales con IVA incluido. No se encontró etiqueta explícita de precio normal en esta muestra; esos campos quedan vacíos. Se encontraron rebajas publicadas en Miraflores grado 1 y Palta Hass Malla: actual/promocional y anterior se guardan separados. Costaba no se convierte en normal. Inicio y término de promoción no aparecieron en los fragmentos leídos: campos vacíos, sin completar fechas.

Ariel 1,8 L muestra precio individual $14.390 y promoción Combina 2 x $16.850. Se registra el total promocional y requisito de dos unidades por separado; no se afirma un precio publicado de compra individual de $8.425 ni se presume qué combinaciones están admitidas. La devolución del 6 % en Pesos Mi Club no se resta del precio. Las condiciones se conservan sin excluir el registro.

## Incidencias que requieren regla antes de ampliar

- El arroz Lider de $1.150 está explícitamente agotado: conserva producto y precio, no se reemplaza por cero ni se usa como disponibilidad confirmada.
- Detergente OMO con título L g tiene Contenido neto 150G en especificaciones. Guardar ambas expresiones y revisar; no resolver por suposición la conversión a litros.
- Packs OMO de productos para preparar mezclan rendimiento y contenido de componentes; uno muestra referencia por litro y otro por unidad. No comparar 6 L del título como contenido homogéneo ni corregir automáticamente el precio de referencia.
- Palta granel muestra $4.990/kg y Contenido neto 500 Gramos. Es precio por peso, no importe garantizado de una pieza; además Ingredientes dice Melon, contradicción evidente de la fuente que queda registrada.
- Palta Hass Malla publica 700 g en el título sin contenido neto en las especificaciones leídas. Conservar procedencia del dato.
- Palta Propal muestra 750 g, presentación Granel, precio $4.990 y referencia $4.990/kg. No inferir el total de 750 g ni corregir la referencia: base de cobro/unidad pendiente de aclaración.
- Disponibilidad no acreditada en un fragmento de ficha no significa agotado: conservar la señal del listado con su propia hora. La carga de secciones y botones es progresiva.

## Dictamen técnico

Factible obtener tarjetas, precios y atributos desde la interfaz en esta sesión; sin control humano en seis tandas y diez fichas. La muestra cumple los límites de etapa B. No acredita acceso estable prolongado ni capacidad de descarga masiva. Antes de ampliar, el método debe manejar carga progresiva y deduplicación, múltiples promociones, pertenencias cruzadas, agotados y campos inconsistentes. Paginación completa y volumen/tiempo global permanecen sin validar.

Los datos quedan como muestra de recolección y revisión: no se aceptan automáticamente para el cálculo del IPW. La cobertura por categoría y el número de SKU no son ponderaciones. El objetivo de mayor cobertura puede continuar en lotes, pero etapas C/D no se inician con este resultado.

## Entregables

- `productos_muestra.csv` y `.json`: diez fichas estructuradas con incidencias y campos faltantes.
- `apariciones_listados.json`: 48 apariciones con texto de evidencia, código y tanda; permite deduplicar 29 códigos.
- `listados_evidencia.json`: seis lecturas del contenido principal, excluyendo cuenta y dirección.
- `fichas_evidencia.json`: diez lecturas de producto, sin recomendaciones ni datos privados.
- `sesion.json` y `resumen_conteos.json`: alcance, contexto, tiempos y conteos.
- `verificacion_local.json`: controles del lote y preservación histórica.

No se generaron capturas visuales de cada producto; evidencia principal textual de interfaz. Los precios históricos y su revisión geográfica pendiente permanecen intactos. No se instaló software ni se implementó un módulo de descarga.
