# Plan de descarga de catálogo Lider por categoría y subcategoría — v1.1

Fecha: 27 de octubre de 2026. Estado: preparado para revisión; ejecución pendiente de autorización. Esta entrega utiliza documentos locales, sin consultar Lider, descargar datos, crear módulos ni programar capturas.

Referencias: [diseño general v2.1](DISEÑO_BASE_IPW_v2_1.md) y [protocolo general v2.1](PROTOCOLO_GENERAL_IPW_v2_1.md).

## 1. Objetivo y alcance propuesto

Obtener la mayor cantidad posible de productos únicos observables del canal Supermercado de Lider, recorriendo todas sus categorías, subcategorías y niveles adicionales accesibles en el contexto Peñalolén, modalidad despacho. Incluye categorías alimentarias y no alimentarias de ese canal, productos con y sin promoción y productos agotados cuando sigan visibles. No exigir homologación INE para guardar un producto.

El alcance propuesto no incluye Mundo Lider, otros comercios, otras comunas, retiro ni compras. Si la navegación deriva a otro canal o vendedor, identificarlo y registrar la incidencia/relación sin incorporarlo silenciosamente al universo de vendedor Lider. Las ofertas de terceros que se encuentren en el canal autorizado se identificarán por vendedor y se mantendrán separadas para que puedan filtrarse.

La etapa A autorizada levantó un inventario de menú: 30 entradas principales, 27 con submenú, 160 grupos y 1.008 enlaces; tres entradas siguen sin submenú obtenido. No son SKU ni categorías terminales certificadas. No se conocen todavía el número de productos, la paginación ni el acceso a todos los destinos; no se inventan estimaciones de volumen. La cobertura alcanzada será la del contexto y período efectivos de observación, no un censo garantizado del comercio.

## 2. Estrategia: amplitud primero, detalle después

1. Levantar el árbol de categorías desde la navegación pública autorizada y conservar nombres originales, padre, ruta, URL y profundidad.
2. Recorrer cada listado y sus páginas/carga adicional, priorizando subcategorías finales. Los listados de categorías padre se usarán para identificar productos no presentes en las ramas finales y comprobar diferencias, sin volver a contar los mismos productos.
3. Guardar de cada aparición todos los campos publicados en el listado y asociarla al producto. No descartar por faltar SKU etiquetado: conservar código fuente o identidad provisional.
4. Completar fichas solo para productos únicos que necesiten campos no disponibles en listados, con una cola deduplicada. Evitar una ficha por cada aparición del mismo producto en distintas categorías.
5. Si la duración o los controles técnicos impiden terminar, cerrar un lote parcial verificable y dejar una cola explícita para una continuación autorizada. No sacrificar trazabilidad para aumentar el número de filas.

La prioridad por Más vendidos se aplicará únicamente si el comercio declara ese orden. Sirve para organizar el recorrido, nunca como ponderador ni como límite de cobertura. No usar búsquedas por palabras como sustituto de un árbol completo; podrían complementar huecos documentados en una etapa autorizada, sin prometer exhaustividad.

## 3. Etapas, entregables y puntos de control

| Etapa propuesta | Trabajo futuro | Entregable verificable | Condición de avance |
|---|---|---|---|
| A. Reconocimiento acotado | Registrar contexto disponible y canal; reconocer árbol y acceso sin exigir dirección; referencia actual Peñalolén/despacho | Inventario de rutas y contextos, método observado, límites y propuesta de lotes | Etapa autorizada y reconocida parcialmente; inventario conservado, sin extracción masiva |
| B. Prueba técnica | Hasta tres subcategorías que existan en el árbol, máximo dos páginas o tandas por cada una y hasta diez fichas únicas en total; incluir formatos/promociones distintos si aparecen | Muestra nueva separada, control de campos, deduplicación y medición del esfuerzo | Autorización de prueba; confirmar método y límites antes del recorrido amplio |
| C. Cobertura de listados | Recorrer las rutas y páginas autorizadas, guardando progreso por rama | Catálogo amplio con pertenencias, tiempos y cola de detalle | Autorización de alcance amplio y límites operativos basados en A–B |
| D. Enriquecimiento | Completar campos faltantes publicados en fichas de productos únicos | Atributos, ofertas y referencias de unidad enlazadas a sus momentos de lectura | Dentro del alcance autorizado; parada ante control o límite |
| E. Reconciliación local | Resolver duplicados, revisar calidad y producir reporte por categoría | Base depurada, exportaciones e informe de cobertura/faltantes | Revisión local de los lotes obtenidos, sin completar huecos mediante consultas no autorizadas |

Las etapas son secuenciales; el documento no las ejecuta ni supone aprobación anticipada de las posteriores. La muestra B es un límite de prueba, no el objetivo de volumen del catálogo final. Los seis arroces históricos serán referencia de validación local; no se recapturan automáticamente.

## 4. Campos que se recogerán

- Identidad: comercio, vendedor, código fuente, SKU/Item/GTIN si aparecen (campos separados), marca, descripción y URL.
- Clasificación: categoría, subcategoría, ruta completa y demás niveles nativos; múltiples pertenencias sin duplicar producto.
- Formato: contenido neto, unidad de medida, presentación/tipo de unidad, unidades por pack y atributos publicados.
- Precios: normal, promocional, actual sin clasificación y anterior publicado separados; moneda e IVA incluido según el criterio aprobado. No convertir “costaba” en normal por suposición.
- Referencias de medida: precio publicado por kg, litro, unidad u otro denominador, indicando a qué precio corresponde cuando se sepa. Un cálculo auxiliar deberá identificarse como calculado.
- Promociones: precio monetario publicado cualquiera sea el origen, etiqueta y condiciones; inicio y término únicamente si aparecen. No deducir precio neto de puntos, devoluciones futuras o porcentajes.
- Trazabilidad: fecha/hora y zona, contexto Peñalolén/despacho, disponibilidad, origen listado/ficha, evidencia mínima, versión del método, incidencias y ejecución.

Los campos ausentes quedan nulos con motivo. No sustituir normal por promocional ni rellenar fechas de vigencia a partir de la fecha de captura. Precios recogidos en listado y ficha a distintas horas permanecen separados o enlazados con su procedencia; no fabricar una observación simultánea. Packs, venta por peso y cantidades variables se identifican para revisión y no se equiparan automáticamente a una unidad fija.

## 5. Lotes, ritmo, interrupciones y reanudación

Propuesta inicial: una sesión activa, una navegación a la vez y ningún recorrido paralelo. Usar espera de carga observable, progreso persistente y deduplicación antes de abrir detalles. El ritmo definitivo y el tamaño de lote se fijarán después de A–B según el acceso permitido y el comportamiento del sitio; no se promete una tasa de solicitudes sin comprobarla.

Cada lote identifica rutas incluidas, página/tanda alcanzada, productos descubiertos, detalles pendientes y primer/último instante. Guardar puntos de control al completar cada página y rama. Si el sitio no permite retomar una página exacta, señalarlo y reconciliar los duplicados en una futura continuación; no fingir que el catálogo quedó congelado.

Paradas: control humano, cierre de sesión que impida acceder a los precios, bloqueo/limitación de acceso, error persistente, límite autorizado o final natural del recorrido. Ante control humano detener el acceso afectado, sin evadirlo mediante endpoints, cuentas, navegadores u otras superficies. Los errores transitorios solo admitirán reintentos acotados dentro del método aprobado, sin insistir ante controles de acceso. No repetir indefinidamente una página que no aporta productos nuevos: verificar la navegación, marcar el bucle y cerrar esa rama como parcial.

Al reanudar, registrar nueva sesión/hora y contexto observable; referencia Peñalolén/despacho. Si no se muestra ubicación, marcar no determinada sin bloquear precios accesibles. Un cambio de contexto conocido se registra como incidencia de comparabilidad, sin mezclarlo silenciosamente con el anterior. Los productos pueden cambiar entre lotes: la descarga amplia tiene un intervalo temporal; no se presenta como una foto simultánea. No comprar ni agregar al carro para confirmar datos. No guardar dirección, cuenta ni credenciales.

## 6. Identidad y conteo de cobertura

Producto único dentro de Lider por código fuente fiable; separar versiones y ofertas por vendedor/contexto. Si no hay código fiable, asignar identidad provisional del estudio basada en evidencia, nunca un SKU comercial inventado. Variantes con código distinto se guardan separadas; variantes bajo un mismo código se distinguen solo si la fuente permite identificarlas inequívocamente.

Un producto en varias rutas suma una vez al total global y una pertenencia por ruta. Los totales de categorías pueden solaparse: no sumarlos para declarar total global. Varias promociones tampoco generan varios SKU. Conservar apariciones brutas para auditoría.

Reporte por comercio, vendedor, contexto y ruta:

| Métrica | Interpretación |
|---|---|
| Rutas descubiertas/completadas/parciales/pendientes | Avance del árbol observado, que puede cambiar |
| Páginas/tandas leídas y pendientes conocidas | Avance de navegación, sin inventar denominador |
| Apariciones y productos únicos | Diferencia entre exposición y catálogo deduplicado |
| Identidades provisionales y variantes sin resolver | Incertidumbre en el conteo de SKU |
| Precios normal/promocional/actual disponibles | Completitud por campo, no disponibilidad comercial garantizada |
| Unidades/formatos interpretables y detalles pendientes | Capacidad de comparación y deuda de enriquecimiento |
| Agotados, bloqueos y errores | Límites de observación, no ceros de precio o catálogo |
| Total anunciado y diferencia, si existe | Comparar solo con mismo alcance/contexto y definición |

No informar “100 % de SKU” sin denominador verificable y compatible. Si se recorrió todo el árbol accesible, describirlo así y conservar las limitaciones; el sitio podría ocultar productos. La mayor cobertura no demuestra cuotas de venta ni peso en el gasto.

## 7. Control local y entregables previstos

Antes de ampliar la ejecución, revisar muestras que cubran normal/promocional/actual, múltiples ofertas, fechas ausentes, tarjeta/cupón, 800 g frente a kg, packs y agotados. Validar ceros iniciales, IDs, rutas múltiples, valores monetarios, moneda, normalizaciones de medida y referencias de evidencia. Reportar conflictos en vez de sobrescribir el precio de fuente.

Entregables previstos, sin crearlos con datos nuevos en esta etapa:

1. Inventario de categorías y subcategorías, con rutas y estado de recorrido.
2. Catálogo único y tabla de pertenencias a categorías.
3. Observaciones de precios, formatos y disponibilidad con horas/contextos.
4. Promociones en tabla separada, condiciones y fechas publicadas.
5. Evidencias mínimas y manifiesto de lotes, errores y reanudación.
6. Exportaciones CSV legibles y almacenamiento Parquet; DuckDB o SQLite como opciones locales gratuitas.
7. Informe de cobertura por categoría/subcategoría, completitud y pendientes.

Herramientas previstas: Python y adaptador de navegación/extracción por comercio, manteniendo normalización y controles comunes del diseño v2.1. La elección concreta del método dependerá de A–B; no se implementa código ni se instalan dependencias ahora. El mapeo INE podrá enriquecerse localmente sin excluir del catálogo los productos pendientes. No se calcula IPW con la descarga por sí sola.

## 8. Calendario y autorización necesarios

No se fijan fechas ni tiempos de finalización sin medir A–B. Orden propuesto: reconocimiento, prueba acotada, revisión de resultados, cobertura por lotes, enriquecimiento y cierre local. El calendario y límites de una ejecución amplia se propondrán con el tamaño real del árbol, tiempos medidos y restricciones encontradas. No hay descarga ni captura diaria programada.

La etapa A ya fue autorizada y produjo inventario de menú. Su antiguo pendiente de confirmar La Reina se deja sin efecto como requisito de recolección. La referencia actual es Peñalolén/despacho por aclaración del usuario. Quedan pendientes las tres ramas sin submenú y la comprobación de destinos/paginación. La etapa B y la descarga amplia siguen sin ejecutar y requieren instrucción de ejecución separada. Esta actualización no las inicia.

## 9. Dirección opcional y preservación histórica — v1.1

No exigir dirección personal ni la misma ubicación en todos los comercios. Recoger precios públicos bajo el contexto disponible; comuna/local/modalidad no determinados no bloquean la base. Si Lider exige dirección para mostrar precios, resolver ese acceso dentro del alcance autorizado sin guardar la dirección exacta. Para Lider se conserva Peñalolén con despacho como referencia declarada actual. No se propone expandir a otras comunas o modalidades deliberadamente; un valor desconocido no se confunde con una nueva zona verificada.

Las observaciones previas etiquetadas La Reina permanecen intactas y con revisión geográfica pendiente. La aclaración actual no autoriza asignarles Peñalolén retrospectivamente. Se conserva la utilidad de sus precios para revisión; los análisis sensibles a localización deben distinguir esa incertidumbre. El inventario de la etapa A es de navegación y no demuestra surtido geográfico. Las confirmaciones antiguas y la observación inicial predeterminada Vitacura se conservan como historia, sin convertirlas en destino probado.

Versión v1.0 archivada como antecedente; v1.1 es el plan de referencia actualizado. Sin descarga, consulta web, migración de datos o programación en esta actualización.
