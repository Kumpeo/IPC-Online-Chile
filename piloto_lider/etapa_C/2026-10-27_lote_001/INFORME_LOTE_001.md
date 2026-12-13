# Etapa C — lote 001: Despensa

Fecha: 27 de octubre de 2026. Descarga de listados autorizada por el usuario por categorías/subcategorías y lotes. Referencia: Peñalolén por declaración del usuario y despacho visible en la sesión; sin guardar dirección exacta ni datos de cuenta. Sin capturas programadas. Etapa C iniciada y aún incompleta: este informe cierra el primer lote, no todo Lider.

## Resultado del lote

- 40 subcategorías del menú de Despensa visitadas; 54 páginas/URLs de navegación y 157 lecturas de contenido principal.
- 2179 apariciones guardadas; **1129 productos únicos por código fuente** en una vista deduplicada del lote.
- 1214 relaciones producto–ruta: un producto puede aparecer en más de una subcategoría. No sumar categorías para obtener un total global.
- 25 rutas con tantos códigos observados como el total anunciado; 15 rutas parciales o sin resultados obtenidos.
- 33 productos de la vista con señal explícita de agotado; sus precios se conservan.
- Sin control humano durante el lote. No se abrieron fichas; enriquecimiento de detalle de etapa D sin ejecutar.

Los códigos son identificadores de fuente del comercio, no SKU etiquetados ni GTIN confirmados. No se inventan esos campos. El total de productos corresponde a este lote nuevo; no incluye como nuevas capturas los antecedentes del piloto o la prueba B.

## Método y continuación

Se usó exclusivamente la interfaz del navegador: rutas publicadas en el inventario A, lectura inicial, carga mediante desplazamientos y páginas de continuación con enlaces explícitamente observados. No se construyeron URLs de páginas no observadas ni se accedió a endpoints. Navegación secuencial, sin consultas paralelas.

Se guardó punto de control tras cada lectura/ruta. Se aplicó un límite de cuatro lecturas por página para evitar insistir en vistas sin progreso; algunas capturas muestran carga en curso y permanecen como evidencia parcial. Se detectaron 14 URLs adicionales publicadas de paginación y se visitaron. Los movimientos al pie y hacia arriba no garantizan haber activado todos los tramos de carga: las diferencias con el total anunciado se mantienen pendientes. No se presenta la igualdad con el total anunciado como censo verificado del comercio.

No hubo acceso humano bloqueado; el cierre es un punto de lote para reconciliar y revisar cobertura. La autorización de C se conserva para continuar dentro de su alcance, pero no existe ejecución automática en segundo plano ni un calendario. La cola puede retomarse con los archivos y el contexto registrados.

## Precios y atributos conservados

Se guardan comercio, código, URL, categoría/grupo/subcategoría, marca cuando se identifica, título, contenido y presentación que se reconocen expresamente en el título, precio actual, rebaja monetaria publicada, anterior y precio por unidad de medida. Las conversiones sintácticas desde título indican su procedencia; no se equiparan a especificaciones comprobadas. Packs y cantidades ambiguas se señalan para revisar. La marca Lider no prueba vendedor Lider: vendedor queda no determinado si la tarjeta no lo acredita.

Normal permanece vacío cuando la fuente solo dice actual o costaba. Rebaja con precio monetario se registra también como promocional; las promociones por varias unidades se guardan aparte con total y cantidad, sin prorratear ni descontar puntos/cashback. Se conservan eventos repetidos de promociones para trazabilidad; no son promociones únicas ni SKU adicionales. Inicio/término no publicados en la tarjeta quedan nulos. Los precios se tratan como finales con IVA según protocolo v2.1.

La vista productos_unicos usa la última lectura con precio de cada código del lote, no el menor precio. Todas las apariciones, horas y evidencias permanecen en observaciones.json; no implica una fotografía simultánea ni selección del precio para el IPW. Precio de índice queda vacío.

## Cobertura por subcategoría

| Grupo | Subcategoría | Total anunciado | Códigos observados | Páginas visitadas | Estado |
|---|---|---:|---:|---:|---|
| Pastas y Salsas | Pastas Cortas | 58 | 49 | 2 | parcial_revisar_carga_y_paginacion |
| Pastas y Salsas | Pastas Largas | 32 | 32 | 1 | total_anunciado_observado |
| Pastas y Salsas | Lasañas y Rellenos | 18 | 18 | 1 | total_anunciado_observado |
| Pastas y Salsas | Pastas Instantáneas | 28 | 28 | 1 | total_anunciado_observado |
| Pastas y Salsas | Pastas Integrales | 7 | 7 | 1 | total_anunciado_observado |
| Pastas y Salsas | Pastas sin gluten | 13 | 13 | 1 | total_anunciado_observado |
| Pastas y Salsas | Salsa para pastas | 73 | 48 | 2 | parcial_revisar_carga_y_paginacion |
| Harinas y Polvos | Harinas Blancas | 29 | 29 | 1 | total_anunciado_observado |
| Harinas y Polvos | Harinas Integrales | 7 | 7 | 1 | total_anunciado_observado |
| Harinas y Polvos | Otras Harinas | 22 | 22 | 1 | total_anunciado_observado |
| Arroz y Legumbres | Arroz | 29 | 29 | 1 | total_anunciado_observado |
| Arroz y Legumbres | Arroz Integral | 3 | 3 | 1 | total_anunciado_observado |
| Arroz y Legumbres | Arroz Preparado | 17 | 17 | 1 | total_anunciado_observado |
| Arroz y Legumbres | Legumbres | 66 | 49 | 2 | parcial_revisar_carga_y_paginacion |
| Arroz y Legumbres | Semillas y Cereales | 50 | 41 | 2 | parcial_revisar_carga_y_paginacion |
| Salsas | Mayonesa | 44 | 44 | 1 | total_anunciado_observado |
| Salsas | Ketchup | 19 | 19 | 1 | total_anunciado_observado |
| Salsas | Mostaza | 23 | 23 | 1 | total_anunciado_observado |
| Salsas | Ají | 22 | 22 | 1 | total_anunciado_observado |
| Salsas | Otras Salsas | 104 | 90 | 3 | parcial_revisar_carga_y_paginacion |
| Aceites y Aderezos | Aceites | 38 | 38 | 1 | total_anunciado_observado |
| Aceites y Aderezos | Aceites de Oliva | 47 | 38 | 2 | parcial_revisar_carga_y_paginacion |
| Aceites y Aderezos | Sal | 43 | 35 | 1 | parcial_revisar_carga_y_paginacion |
| Aceites y Aderezos | Vinagres y Sucedáneos | 43 | 35 | 1 | parcial_revisar_carga_y_paginacion |
| Aceites y Aderezos | Condimentos | 169 | 124 | 4 | parcial_revisar_carga_y_paginacion |
| Conservas | Pescados en Conserva | 39 | 35 | 1 | parcial_revisar_carga_y_paginacion |
| Conservas | Mariscos en Conserva | 33 | 33 | 1 | total_anunciado_observado |
| Conservas | Verduras en Conserva | 55 | 46 | 2 | parcial_revisar_carga_y_paginacion |
| Conservas | Frutas en Conserva | 40 | 40 | 1 | total_anunciado_observado |
| Alimentos Instantáneos | Puré | 10 | 10 | 1 | total_anunciado_observado |
| Alimentos Instantáneos | Rincón del Mundo | 45 | 36 | 2 | parcial_revisar_carga_y_paginacion |
| Alimentos Instantáneos | Sopas y Cremas | 65 | 39 | 2 | parcial_revisar_carga_y_paginacion |
| Alimentos Instantáneos | Comida Instantánea | 26 | 26 | 1 | total_anunciado_observado |
| Alimentos Instantáneos | Bases y Caldos | 64 | 43 | 2 | parcial_revisar_carga_y_paginacion |
| Cocina Internacional | Cocina Árabe | 8 | 8 | 1 | total_anunciado_observado |
| Cocina Internacional | Cocina India | No determinado | 0 | 1 | sin_productos_obtenidos_no_equivale_a_vacio |
| Cocina Internacional | Cocina Mexicana | 9 | 9 | 1 | total_anunciado_observado |
| Cocina Internacional | Cocina Oriental | 10 | 10 | 1 | total_anunciado_observado |
| Cocina Internacional | Cocina Peruana | 12 | 12 | 1 | total_anunciado_observado |
| Cocina Internacional | Cocina Thai | 7 | 7 | 1 | total_anunciado_observado |

## Pendientes y límites

La cola contiene **829 rutas**: 15 de Despensa que necesitan completar/verificar carga y 814 enlaces de submenú de otras entradas todavía no recorridas. El inventario A tenía 854 enlaces de submenú; estos son rutas, no categorías independientes o SKU. Además existen enlaces agregados y tres entradas de menú sin submenú obtenido; quedan como límites de inventario, no catálogo vacío. Los destinos de otros canales se deben identificar antes de incorporar productos a este universo.

Primero revisar las diferencias de Despensa y la carga en curso; después continuar por lotes de otras familias del inventario, conservando rutas transversales (marcas/campañas) separadas para evitar doble conteo. Cocina India no produjo productos en las lecturas; no se concluye que su catálogo sea vacío. No se infiere un porcentaje global de cobertura ni tiempo restante de todo Lider.

Las incidencias de etapa B siguen conservadas en sus archivos y no se consideran resueltas por una lectura nueva del listado. Este lote señala sus propios faltantes y packs sin modificar el histórico. No se aceptan automáticamente observaciones para cálculo, no se cambian pesos INE y no se eliminan precios por agotado o ubicación desconocida.

## Archivos

- **productos_unicos.csv**: vista legible de 1129 productos, con precios y campos de contexto/incidencias.
- productos_unicos.json: misma vista estructurada.
- observaciones.json: eventos completos y evidencia textual de tarjetas.
- producto_categoria.csv/json: pertenencias sin duplicar identidad.
- promociones.csv/json: ofertas por varias unidades y condiciones observadas, sin inferir precio individual.
- cobertura_subcategorias.csv/json: cobertura y diferencias por ruta.
- incidencias.json: incidencias por evento; no confundir su frecuencia con productos únicos.
- cola_pendiente.json: rutas parciales y no recorridas.
- lecturas.json, avance.json y sesion.json: evidencia de navegación y puntos de avance.
- resumen_lote.json y verificacion_local.json: conteos y controles locales.

No se capturaron imágenes individuales ni se guardó HTML de cuentas. No se creó ni programó un servicio de descarga. Los archivos históricos de precios y sus pendientes geográficos permanecen intactos.
