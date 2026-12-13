# Etapa C — revisión de las siete rutas del lote 006

Fecha: 28-10-2026, America/Santiago.

## Resultado

Las cinco subcategorías parciales de Mascotas igualan ahora el último total anunciado. La sexta ruta parcial era la entrada general de Platos Preparados: quedó revisada y diferenciada como nodo no terminal, sin declarar cobertura total. Quiches y Tortillas se revisó nuevamente y sigue sin resultados verificables.

94 lecturas, 2.029 apariciones válidas, 352 códigos fuente distintos en la revisión y 138 nuevos. El consolidado pasa de 7.473 a 7.611 códigos fuente únicos; la cola global pasa de 581 a 576 rutas, conservando la revisión del nodo general y Quiches/Tortillas pendientes.

| Categoría / grupo / ruta | Antes | Códigos acumulados | Total anunciado | Estado |
|---|---:|---:|---:|---|
| Mascotas / Perro / Alimento Humedo | 25 | 46 | 46 | igual_total_anunciado |
| Mascotas / Perro / Snack y Premios | 35 | 84 | 84 | igual_total_anunciado |
| Mascotas / Perro / Accesorios y Juguetes | 80 | 113 | 113 | igual_total_anunciado |
| Mascotas / Gato / Alimento Seco | 34 | 51 | 51 | igual_total_anunciado |
| Mascotas / Gato / Snack y Premios | 31 | 52 | 52 | igual_total_anunciado |
| Platos Preparados / Platos Listos Familiar / Quiches y Tortillas | 0 | 0 | No verificable | sin_resultados_verificables |
| Platos Preparados / Postres / Ir a la Categoría | 38 | 38 | No verificable | entrada_general_revisada_sin_denominador |

La cobertura acumulada une códigos del lote original y esta revisión; no es una fotografía simultánea ni garantiza censo estable o stock. Código fuente no equivale a SKU/GTIN confirmado.

## Entrada general y clasificación

La URL /content/platos-preparados/17061702 tiene encabezados de pizzas, empanadas y platos preparados. El grupo «Postres» procede de la ubicación del enlace en el inventario de menú y no acredita la categoría de sus productos. La evidencia se guarda en revision_entrada_categoria.json.

En los nuevos eventos y en la vista vigente de relaciones, la entrada general se identifica como entrada_general_no_terminal y grupo/subcategoría aplicables quedan nulos; los datos del menú se conservan como contexto. Las relaciones anteriores que apuntaban a esa misma URL se corrigen únicamente en la nueva vista derivada, conservando los archivos históricos intactos. No se convierten todas esas apariciones en productos Postres ni se inventa un denominador para cerrar cobertura.

Quiches y Tortillas volvió a abrirse en su ruta guardada y no entregó tarjetas o total verificable. No se declara vacía ni se usan productos de otras rutas para cerrar esa incidencia.

## Contexto y conservación

Peñalolén/despacho se mantiene por instrucción del usuario; despacho se observó en la interfaz. No se guarda dirección privada ni se acredita geolocalización independiente. Los históricos y su revisión geográfica permanecen intactos.

Se recorrieron listados y enlaces públicos de paginación de las siete rutas, sin fichas, compras, ampliación ni programación diaria. No se observó un control humano nuevo. Los timestamps UTC mantienen los momentos reales de lectura.

La base consolidada selecciona la última lectura con precio, no el mínimo, y conserva eventos anteriores separados. Los códigos mantienen ceros iniciales. Precios finales con IVA por criterio aprobado; actual, promocional explícito y anterior Costaba separados. Precio normal no se infiere desde Costaba; ofertas por cantidad no generan un precio individual supuesto y fechas ausentes siguen nulas. Texto fuente conserva condiciones.

Marca, contenido, unidades y presentación proceden del título y tarjeta; packs y PUM incoherentes siguen sujetos a revisión. No se homologan alimentos para mascotas a alimentos humanos. Vendedor, SKU/Item/GTIN no acreditados permanecen nulos y precio_indice sigue nulo. Todas las incidencias y pendientes fuera de estas rutas permanecen sin cambios.

## Archivos vigentes

- productos_consolidados.csv / .json: catálogo de 7.611 códigos.
- cobertura_revision.csv / .json: comparación y estados.
- observaciones_revision.json y lecturas_tarjetas.json: eventos y evidencia.
- revision_entrada_categoria.json: dictamen del nodo general.
- pertenencias_consolidadas.csv: relaciones vigentes corregidas del nodo general.
- cola_pendiente_actualizada.json: pendientes globales.
- promociones_revision.csv e incidencias_revision.json: condiciones y limitaciones.
- avance.json, sesion.json y verificacion_local.json: trazabilidad y ocho controles correctos, incluidos 11 archivos históricos intactos.

La carpeta padre conserva el cierre original del lote 006. Esta subcarpeta contiene el consolidado vigente posterior a la revisión.
