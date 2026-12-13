# Etapa C - Lote 007: Higiene y Cuidado Personal

Fecha local: 28-10-2026. Referencia: Peñalolén y despacho, por declaración del usuario. La modalidad despacho se observó en el navegador; la comuna no fue geolocalizada de manera independiente. La revisión geográfica sigue pendiente. No se registraron direcciones precisas.

Se revisaron las 28 rutas del lote desde el inventario pendiente: cuidado bucal, desodorantes y cuidado corporal, jabones, protección femenina, salud y suplementos y cuidado del adulto mayor. Se navegaron listados y enlaces de paginación publicados, sin abrir fichas ni iniciar programación diaria.

Se incorporaron **984 códigos nuevos**, dejando **8595 códigos fuente únicos** en el consolidado. El lote contiene 987 códigos distintos y 2037 eventos de tarjeta deduplicados por ruta, página, producto, patrocinio y texto. Los eventos no son SKU adicionales. Los códigos proceden de las URL; no constituyen SKU ni GTIN confirmados.

**Cobertura:** 12 rutas igualan su total anunciado, 15 quedan parciales y una sin resultados verificables. Igualar el contador acredita concordancia con esa lectura, sin garantizar exhaustividad permanente del catálogo. La cola global contiene 564 rutas pendientes; las incidencias de rutas ajenas al lote se conservaron sin cambios.

| Grupo | Ruta | Códigos orgánicos | Total anunciado | Estado |
|---|---|---:|---:|---|
| Cuidado Bucal | Pasta Dental | 71 | 119 | parcial |
| Cuidado Bucal | Cepillo Dental | 68 | 103 | parcial |
| Cuidado Bucal | Enjuague Bucal | 30 | 51 | parcial |
| Cuidado Bucal | Hilo dental y accesorios | 13 | 13 | igual_total_anunciado |
| Cuidado Bucal | Revisar Todo | 83 | 282 | parcial |
| Desodorantes y cuidado corporal | Desodorantes | 205 | 272 | parcial |
| Desodorantes y cuidado corporal | Accesorios de baño | 23 | 23 | igual_total_anunciado |
| Desodorantes y cuidado corporal | Revisar Todo | 242 | 295 | parcial |
| Jabones | Jabón liquido | 94 | 117 | parcial |
| Jabones | Gel de ducha | 24 | 24 | igual_total_anunciado |
| Jabones | Jabón en barra | 35 | 35 | igual_total_anunciado |
| Jabones | Jabones infantiles | 8 | 8 | igual_total_anunciado |
| Jabones | Revisar Todo | 167 | 184 | parcial |
| Protección femenina | Calzones y copas menstruales | 3 | 3 | igual_total_anunciado |
| Protección femenina | Protectores diarios | 15 | 31 | parcial |
| Protección femenina | Toallas higienicas y tampones | 56 | 87 | parcial |
| Protección femenina | Jabones intimos y pañitos | 11 | 11 | igual_total_anunciado |
| Protección femenina | Incontinencia | 17 | 17 | igual_total_anunciado |
| Protección femenina | Revisar Todo | 70 | 147 | parcial |
| Salud y suplementos | Vitaminas y suplementos | 39 | 71 | parcial |
| Salud y suplementos | Primeros auxilios | 26 | 58 | parcial |
| Salud y suplementos | Bienestar sexual | 30 | 30 | igual_total_anunciado |
| Salud y suplementos | Revisar Todo | 104 | 159 | parcial |
| Cuidado adulto mayor | Lentes de descanso | 0 | No verificable | sin_resultados_verificables |
| Cuidado adulto mayor | Pants y pañales | 47 | 47 | igual_total_anunciado |
| Cuidado adulto mayor | Apósitos y toallas húmedas | 2 | 2 | igual_total_anunciado |
| Cuidado adulto mayor | Protectores de cama y accesorios | 9 | 9 | igual_total_anunciado |
| Cuidado adulto mayor | Revisar Todo | 57 | 58 | parcial |

## Tratamiento de datos e incidencias

- Se preservan las tarjetas patrocinadas, separadas de las pertenencias orgánicas y excluidas del conteo de cobertura. Una aparición patrocinada no acredita pertenencia a la subcategoría. Las entradas Revisar Todo corresponden al nivel de grupo, sin inventar asignaciones a sus subcategorías.
- Los precios se tratan como finales con IVA incluido por el criterio del proyecto, sin sumar 19%. Esto no representa una nueva verificación tributaria del comercio.
- Se conserva precio actual, precio promocional cuando existe la etiqueta Rebaja y precio anterior Costaba. Costaba no se convierte en precio normal confirmado. El precio normal queda nulo cuando no está identificado inequívocamente en la tarjeta. No se calculó precio para el índice.
- Las ofertas por cantidad están en promociones_cantidad.csv/json con cantidad y total publicados. No se infiere un precio individual. Las fechas permanecen nulas porque no fueron publicadas en las tarjetas leídas.
- Se conserva precio por medida con denominadores exactos: 100g, 100ml, 100un, un, kg y lt. No se cambia 100g por kg ni 100ml por litro. Los 100un y las discrepancias de dimensión entre título y PUM quedan señalados para revisión, sin corregir valores de la fuente.
- Las medidas extraídas del título son atributos provisionales. Se preservan los componentes publicados y se señalan packs; no se calcula contenido total a partir de un título ambiguo. Marca no equivale a vendedor.
- La carga dinámica dejó diferencias en 15 rutas pese a recorrer su paginación. Hubo interrupciones por el límite de tiempo de la herramienta; se retomó desde checkpoints guardados. No se interpretan como productos inexistentes o retirados. Lentes de descanso no entregó contenido verificable, lo que tampoco prueba catálogo vacío.
- El orden observado fue Más relevantes; no se acredita Más vendidos ni se aplica como ponderador.

## Archivos y verificación

- productos_consolidados.csv/json: vista vigente que parte de los 7.611 códigos anteriores y agrega este lote. Prioriza la última lectura con precio, no el mínimo. Las observaciones anteriores siguen en sus archivos originales.
- observaciones_lote.csv/json: eventos del lote con texto, URL, momento e índice de evidencia.
- lecturas_tarjetas.json: evidencia DOM pública local, con 551 lecturas, incluidas las de carga incompleta. Una lectura repetida por desplazamiento no es una observación independiente para el índice.
- pertenencias_consolidadas.csv/json: relaciones entre códigos y rutas, distinguiendo publicidad. Conserva la corrección previa del nodo general de Platos Preparados.
- cobertura_lote.csv/json y cola_pendiente_actualizada.json: cobertura e incidencias abiertas.
- verificacion_local.json: unicidad de códigos e IDs, precios positivos o nulos, cola externa intacta y las 11 huellas históricas coincidentes. No hubo lecturas con ID de categoría distinto del previsto.

Próximo trabajo de cobertura: completar las 15 rutas parciales y revisar Lentes de descanso. El enriquecimiento de fichas, validación SKU/GTIN y homologación INE quedan pendientes; este lote no declara productos aceptados para el cálculo del IPW.
